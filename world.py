from collections.abc import Mapping
from typing import Any

from Options import OptionError
from worlds.AutoWorld import World

from . import items, locations, regions, rules, web_world
from . import options as wynncraft_options  # rename due to a name conflict with World.options
from .data.loader import all_dungeons, all_quests, all_raids
from .options import default_dungeon_map, default_quest_map, default_raid_map


class WynncraftWorld(World):
    """
    Wynncraft is a Minecraft MMORPG with completely custom abilities and combat.
    """

    game = "Wynncraft"

    web = web_world.WynncraftWebWorld()

    options_dataclass = wynncraft_options.WynncraftOptions
    options: wynncraft_options.WynncraftOptions

    location_name_to_id = locations.location_name_to_id
    item_name_to_id = items.item_name_to_id

    origin_region_name = "Menu"

    all_regions: list[str]
    unlockable_regions: list[str]
    max_level: int
    goal_dungeon: str
    goal_quest: str
    goal_raid: str

    is_level_goal: bool
    is_dungeon_goal: bool
    is_quest_goal: bool
    is_raid_goal: bool

    def generate_early(self) -> None:
        self.all_regions = []
        self.unlockable_regions = []

        if self.options.goal_type.value == self.options.goal_type.option_level:
            self.max_level = self.options.goal_level.value - 1

        elif self.options.goal_type.value == self.options.goal_type.option_dungeon:
            if isinstance(self.options.goal_dungeon.value, int):
                if not int(self.options.goal_dungeon.value) in default_dungeon_map:
                    raise OptionError("Invalid dungeon choice")
                dungeon = default_dungeon_map[int(self.options.goal_dungeon.value)]

            else:
                if not str(self.options.goal_dungeon.value) in all_dungeons:
                    raise OptionError("Could not find dungeon: " + str(self.options.goal_dungeon.value))
                dungeon = str(self.options.goal_dungeon.value)

            self.goal_dungeon = "Complete: " + dungeon
            self.max_level = all_dungeons[dungeon] + self.options.extra_content_levels.value

        elif self.options.goal_type.value == self.options.goal_type.option_quest:
            if isinstance(self.options.goal_quest.value, int):
                if not int(self.options.goal_quest.value) in default_quest_map:
                    raise OptionError("Invalid quest choice")
                quest = default_quest_map[int(self.options.goal_quest.value)]

            else:
                if not str(self.options.goal_quest.value) in all_quests:
                    raise OptionError("Could not find quest: " + str(self.options.goal_quest.value))
                quest = str(self.options.goal_quest.value)

            self.goal_quest = "Complete: " + quest
            self.max_level = all_quests[quest] + self.options.extra_content_levels.value

        elif self.options.goal_type.value == self.options.goal_type.option_raid:
            if isinstance(self.options.goal_raid.value, int):
                if not int(self.options.goal_raid.value) in default_raid_map:
                    raise OptionError("Invalid raid choice")
                raid = default_raid_map[int(self.options.goal_raid.value)]
            else:
                if not str(self.options.goal_raid.value) in all_raids:
                    raise OptionError("Could not find raid: " + str(self.options.goal_raid.value))
                raid = str(self.options.goal_raid.value)

            self.goal_raid = "Complete: " + raid
            self.max_level = all_raids[raid] + self.options.extra_content_levels.value

        else:
            raise OptionError("Invalid objective")

        self.is_level_goal = self.options.goal_type.value == self.options.goal_type.option_level
        self.is_dungeon_goal = self.options.goal_type.value == self.options.goal_type.option_dungeon
        self.is_quest_goal = self.options.goal_type.value == self.options.goal_type.option_quest
        self.is_raid_goal = self.options.goal_type.value == self.options.goal_type.option_raid

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.WynncraftItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        slot_data = self.options.as_dict(
            "goal_type",
            "goal_level",
            "extra_content_levels",

            "region_lock_mode",
            "locked_region_enforcement",
            "locked_region_countdown",

            "starting_max_level",
            "level_increment",
            "gear_lock_mode",
            "gear_rarity_mode",
            "starting_gear_level",
            "gear_level_increment",

            "quest_checks",
            "mini_quest_checks",
            "cave_checks",
            "dungeon_checks",
            "corrupted_dungeon_checks",
            "level_checks",
            "territory_checks",
            "secret_checks",
            "raid_checks",
            "lootrun_checks",
            "time_trial_checks",

            "early_territory_levels",
            "logical_levels",
            "logical_gear_levels",
            "logical_grind_spots",
            "logical_mounts",
            "dungeon_quests",

            "trap_duration",

            "death_link"
        )

        if hasattr(self, "goal_dungeon"):
            slot_data["goal_dungeon"] = self.goal_dungeon
        else:
            slot_data["goal_dungeon"] = ""

        if hasattr(self, "goal_quest"):
            slot_data["goal_quest"] = self.goal_quest
        else:
            slot_data["goal_quest"] = ""

        if hasattr(self, "goal_raid"):
            slot_data["goal_raid"] = self.goal_raid
        else:
            slot_data["goal_raid"] = ""

        slot_data["world_version"] = self.world_version.as_simple_string()

        return slot_data

    def location_enabled(self, loc_type: str):
        match loc_type:
            case "Quest":
                return self.options.quest_checks.value
            case "Mini-Quest":
                return self.options.mini_quest_checks.value
            case "Dungeon":
                return self.options.dungeon_checks.value
            case "C-Dungeon":
                return self.options.corrupted_dungeon_checks.value
            case "Cave":
                return self.options.cave_checks.value
            case "Level":
                return self.options.level_checks.value
            case "Territory":
                return self.options.territory_checks.value
            case "Secret":
                return self.options.secret_checks.value
            case "Raid":
                return self.options.raid_checks.value
            case "Lootrun":
                return self.options.lootrun_checks.value
            case "Time Trial":
                return self.options.time_trial_checks.value
            case _:
                return False

    def level_rule_enabled(self, rule_type: str):
        match rule_type:
            case "Region":
                return self.options.logical_levels.value
            case "Grind Spot":
                return self.options.logical_grind_spots.value
            case "Mount":
                return self.options.logical_mounts.value
            case _:
                return False
