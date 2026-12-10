from __future__ import annotations

from operator import indexOf
from typing import TYPE_CHECKING

from math import ceil

from rule_builder.rules import Has, True_, False_, CanReachRegion, CanReachLocation, Rule

from .data import loader
from .options import RegionLockMode

if TYPE_CHECKING:
    from .world import WynncraftWorld


def set_all_rules(world: WynncraftWorld) -> None:
    set_all_entrance_rules(world)
    set_all_level_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: WynncraftWorld) -> None:
    access_rules = {}

    for access_row in loader.access_rows:
        if int(access_row[loader.LEVEL]) > world.max_level:
            continue
        access_rules[access_row[loader.ACCESS_REGION]] = access_row[loader.PREREQS]

    for row in loader.rows:
        if row[loader.TYPE] != "Region":
            continue
        if int(row[loader.LEVEL]) > world.max_level:
            continue
        if len(row[loader.CONNECTIONS]) == 0:
            continue

        for connection in row[loader.CONNECTIONS]:
            if not connection in world.unlockable_regions:
                continue

            entrance = world.get_entrance(f"{row[loader.NAME]} to {connection}")

            access_rule = True_()
            if connection in access_rules:
                for location in access_rules[connection]:
                    access_rule = access_rule & CanReachLocation(location)

                    indirect_locations = [location]

                    while len(indirect_locations) > 0:
                        next_location = indirect_locations[0]
                        for region in loader.prereqs[next_location][loader.REGION]:
                            world.multiworld.register_indirect_condition(world.get_region(region), entrance)
                        for prereq in loader.prereqs[next_location][loader.PREREQS]:
                            indirect_locations.append(prereq)
                        indirect_locations.pop(0)

            unlock_rule = True_()

            match world.options.region_lock_mode.value:
                case RegionLockMode.option_full:
                    unlock_rule = Has(f"Region: {connection}")
                case RegionLockMode.option_zones:
                    unlock_rule = Has(loader.region_zone[connection])
                case RegionLockMode.option_areas:
                    unlock_rule = Has(loader.region_area[connection])

            world.set_rule(entrance, unlock_rule & Has(
                "Level " + str(max(1, int(row[loader.LEVEL]) - world.options.early_territory_levels.value))) & access_rule)


def set_all_level_rules(world: WynncraftWorld) -> None:
    def set_level_logic(level: int) -> None:
        rule = Has("Level " + str(level - 1))

        for rule_row in loader.level_rows:
            if int(rule_row[loader.LEVEL]) != level or not world.level_rule_enabled(rule_row[loader.TYPE]):
                continue

            sub_rule = False_()
            for region in rule_row[loader.LVL_REGIONS]:
                sub_rule = sub_rule | CanReachRegion(region)

            for location in rule_row[loader.PREREQS]:
                sub_rule = sub_rule | CanReachLocation(location)

            rule = rule & sub_rule

        if (level - 1) % 5 == 0:
            rule = rule & Has("Gear Level " + str(level) + " Access")

        world.set_rule(world.get_location("Level Cap: " + str(level)), rule & Has("Progressive Max Level", count=max_levels_needed(level, world)))

    for i in range(2, world.max_level + 1):
        set_level_logic(i)
        if world.options.logical_gear_levels.value:
            gear_level_entrance = world.get_location("Gear Level Cap: " + str(i))
            world.set_rule(gear_level_entrance, gear_access_rule(world, i))

    if world.is_level_goal:
        world.set_rule(world.get_location("Level Up: " + str(world.options.goal_level.value)),
                       Has("Progressive Max Level", count=max_levels_needed(int(world.options.goal_level.value), world)) &
                       Has("Level " + str(int(world.options.goal_level.value) - 1)))


def set_all_location_rules(world: WynncraftWorld) -> None:
    for row in loader.rows:
        if row[loader.AP] != "Location" or row[loader.LEVEL] == "" or int(row[loader.LEVEL]) > world.max_level:
            continue

        if (not world.location_enabled(row[loader.TYPE]) and row[loader.IS_PREREQ] == "FALSE" and not
        ((world.is_dungeon_goal and row[loader.NAME] == world.goal_dungeon) or
         (world.is_quest_goal and row[loader.NAME] == world.goal_quest) or
         (world.is_raid_goal and row[loader.NAME] == world.goal_raid))):
            continue

        regions = row[loader.REGION].copy()

        if row[loader.TYPE] == "Level":
            world.get_location(row[loader.NAME]).item_rule = lambda item: item.name != "Progressive Max Level"
            world.set_rule(world.get_location(row[loader.NAME]), Has("Level " + row[loader.LEVEL]))
            continue
        else:
            rule = True_()
            if len(regions) > 1:
                del regions[0]
                for region in regions:
                    rule = rule & CanReachRegion(region)

            for alt_region in row[loader.ALT_REGIONS]:
                match world.options.region_lock_mode.value:
                    case RegionLockMode.option_full:
                        rule = rule & Has("Region: " + alt_region)
                    case RegionLockMode.option_zones:
                        rule = rule & Has(loader.region_zone[alt_region])
                    case RegionLockMode.option_areas:
                        rule = rule & Has(loader.region_area[alt_region])

            if row[loader.PREREQS] != "" and not (row[loader.TYPE] == "Dungeon" and not world.options.dungeon_quests.value):
                for prereq in row[loader.PREREQS]:
                    rule = rule & CanReachLocation(prereq)

            if row[loader.GEAR_REQ] != "":
                gear_reqs = row[loader.GEAR_REQ].split(", ")
                for req in gear_reqs:
                    rule = rule & gear_rule(world, req)

        if row[loader.TYPE] == "Territory":
            world.set_rule(world.get_location(row[loader.NAME]), Has(
                "Level " + str(max(1, int(row[loader.LEVEL]) - world.options.early_territory_levels.value))) & rule)
        else:
            world.set_rule(world.get_location(row[loader.NAME]), Has("Level " + row[loader.LEVEL]) & rule)


def set_completion_condition(world: WynncraftWorld) -> None:
    world.set_completion_rule(Has("Victory"))


def max_levels_needed(level: int, world: WynncraftWorld):
    if level <= 0:
        return 0
    return ceil((level - world.options.starting_max_level.value) / world.options.level_increment.value)


def gear_levels_needed(level: int, world: WynncraftWorld):
    return ceil((level - world.options.starting_gear_level) / world.options.gear_level_increment.value)


gear_rarities = ["Unique", "Rare", "Legendary+"]
def gear_rule(world: WynncraftWorld, requirement: str) -> Rule:
    if world.options.gear_lock_mode.value == world.options.gear_lock_mode.option_off:
        return True_()
    parts = requirement.split(" ")
    if world.options.gear_lock_mode.value == world.options.gear_lock_mode.option_unified:
        parts[1] = "Gear"
    if world.options.gear_rarity_mode.value == world.options.gear_rarity_mode.option_separate:
        return Has("Progressive " + parts[0] + " " + parts[1], count=int(gear_levels_needed(int(parts[2]), world)))
    elif world.options.gear_rarity_mode.value == world.options.gear_rarity_mode.option_progressive:
        return (Has("Progressive " + parts[1], count=int(gear_levels_needed(int(parts[2]), world))) &
            Has("Progressive " + parts[1] + " Rarity", count=indexOf(gear_rarities, parts[0])+1))
    else:
        return Has("Progressive " + parts[1], count=int(gear_levels_needed(int(parts[2]), world)))


def gear_access_rule(world: WynncraftWorld, level: int) -> Rule:
    if world.options.gear_lock_mode.value == world.options.gear_lock_mode.option_off:
        return True_()

    gear_types = []
    if world.options.gear_lock_mode.value == world.options.gear_lock_mode.option_full:
        gear_types += ["Armor", "Weapons"]
    elif world.options.gear_lock_mode.value == world.options.gear_lock_mode.option_unified:
        gear_types += ["Gear"]

    rule = True_()
    levels_needed = int(gear_levels_needed(level, world))
    if world.options.gear_rarity_mode.value == world.options.gear_rarity_mode.option_separate:
        for gear in gear_types:
            rule = rule & (
                    Has("Progressive Unique " + gear, count=levels_needed) |
                    Has("Progressive Rare " + gear, count=levels_needed) |
                    Has("Progressive Legendary+ " + gear, count=levels_needed)
            )
    else:
        for gear in gear_types:
            rule = rule & Has("Progressive " + gear, count=levels_needed)

    return rule
