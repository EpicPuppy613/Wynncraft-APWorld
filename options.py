from dataclasses import dataclass

from Options import OptionGroup, PerGameCommonOptions, Range, Choice, Toggle, TextChoice

# --- Goal Options ---

class GoalType(Choice):
    """
    Level: Reach the target level
    Dungeon: Complete the specified dungeon
    Quest: Complete the specified quest
    Raid: Complete the specified raid
    """

    display_name = "Objective"

    option_level = 0
    option_dungeon = 1
    option_quest = 2
    option_raid = 3

    default = 0

class GoalLevel(Range):
    """
    'Level' objective only:
    The level to reach to win the game.
    """

    display_name = "Goal Level"

    range_start = 10
    range_end = 121
    default = 30

default_dungeon_map = {
    0: "Infested Pit",
    1: "Underworld Crypt",
    2: "Timelost Sanctum",
    3: "Sand-Swept Tomb",
    4: "Ice Barrows",
    5: "Undergrowth Ruins",
    6: "Galleon's Graveyard",
    7: "Corrupted Lost Sanctuary",
    8: "Fallen Factory",
    9: "Eldritch Outlook"
}

class GoalDungeon(TextChoice):
    """
    'Dungeon' objective only:
    The dungeon to beat to win the game.
    Can be set to any dungeon in the game.
    """

    display_name = "Goal Dungeon"

    option_pit = 0
    option_crypt = 1
    option_sanctum = 2
    option_tomb = 3
    option_barrows = 4
    option_ruins = 5
    option_graveyard = 6
    option_corrupt_sanctuary = 7
    option_factory = 8
    option_outlook = 9

    default = option_tomb

    @classmethod
    def get_option_name(cls, value: str | int) -> str:
        if isinstance(value, str):
            return value
        if value in default_dungeon_map:
            return default_dungeon_map[value]
        else:
            return ""

default_quest_map = {
    0: "Arachnids' Ascent",
    1: "Kingdom of Sand",
    2: "Heart of Llevigar",
    3: "Jungle Fever",
    4: "The Worm Holes",
    5: "Redbeard's Booty",
    6: "WynnExcavation Site D",
    7: "Reincarnation",
    8: "Tower of Ascension",
    9: "The Realm of Light",
    10: "The Feathers Fly Part II",
    11: "The Breaking Point",
    12: "A Hunter's Calling",
    13: "Apotheosis"
}

class GoalQuest(TextChoice):
    """
    'Quest' objective only:
    The quest to complete to win the game.
    Can be set to any quest in the game.
    """

    display_name = "Goal Quest"

    option_arachnid = 0
    option_sand = 1
    option_llevigar = 2
    option_jungle = 3
    option_worm = 4
    option_redbeard = 5
    option_excavation = 6
    option_reincarnation = 7
    option_ascension = 8
    option_light = 9
    option_feathers = 10
    option_breaking = 11
    option_hunters = 12
    option_apotheosis = 13

    default = option_llevigar

    @classmethod
    def get_option_name(cls, value: str | int) -> str:
        if isinstance(value, str):
            return value
        if value in default_quest_map:
            return default_quest_map[value]
        else:
            return ""

default_raid_map = {
    0: "Nest of the Grootslangs",
    1: "Orphion's Nexus of Light",
    2: "The Canyon Colossus",
    3: "The Nameless Anomaly",
    4: "The Wartorn Palace"
}

class GoalRaid(TextChoice):
    """
    'Raid' objective only:
    The raid to complete to win the game.
    """

    display_name = "Goal Raid"

    option_notg = 0
    option_onol = 1
    option_tcc = 2
    option_tna = 3
    option_twp = 4

    default = option_notg

    @classmethod
    def get_option_name(cls, value: str | int) -> str:
        if isinstance(value, str):
            return value
        if value in default_raid_map:
            return default_raid_map[value]
        else:
            return ""

class ExtraContentLevels(Range):
    """
    'Dungeon' or 'Quest' objective only:
    Additional levels above the goal's level
    to include in the randomizer.
    """

    display_name = "Extra Content Levels"

    range_start = 0
    range_end = 10

    default = 0

# --- Region Lock Options ---

class RegionLockMode(Choice):
    """
    Determines how many regions are unlocked each item.
    Full: Each individual region is unlocked with an item
    Zones: Groups of 2-5 regions are unlocked with an item
    Areas: Groups of 2-5 zones are unlocked with an item
    """
    display_name = "Mode"

    option_full = 0
    option_zones = 1
    option_areas = 2
    option_off = 3

    default = 1

class StartingRoute(Choice):
    """
    How much of the route from Ragni to Detlas to start unlocked
    None: WARNING - May cause generation errors
    Alekin: Ragni -> Alekin
    Detlas: Ragni -> Detlas
    """

    display_name = "Starting Route"

    option_none = 0
    option_alekin = 1
    option_detlas = 2

    default = 1

class LockedRegionEnforcement(Choice):
    """
    Kill: Run /kill upon entering any locked region.
    Countdown: Run /kill after being in a locked region for a certain amount of time.
    Lenient: No locked region enforcement.
    """

    display_name = "Locked Region Enforcement"

    option_kill = 0
    option_countdown = 1
    option_lenient = 2

    default = option_countdown

class LockedRegionCountdown(Range):
    """
    'Countdown' enforcement only:
    The number of seconds in a locked region until /kill is run.
    """

    display_name = "Locked Region Countdown"

    range_start = 1
    range_end = 60
    default = 3

# --- Progression Options ---

class StartingMaxLevel(Range):
    """
    Initial max level.
    Amount of "Progressive Max Level" items will be adjusted to match.
    """

    display_name = "Starting Max Level"

    range_start = 1
    range_end = 121

    default = 1

class LevelIncrement(Range):
    """
    How many levels each max level item increases by.
    Amount of "Progressive Max Level" items will be adjected to match.
    """

    display_name = "Level Increment"

    range_start = 1
    range_end = 20
    default = 1

class ExtraMaxLevels(Range):
    """
    Number of filler items to convert to extra max level items.
    This should make it easier to get all max levels needed to win, as well as reducing how much you get stuck.
    Not all of these are guaranteed to be added, depending on item and location counts during generation.
    """

    display_name = "Extra Level Items"

    range_start = 0
    range_end = 25
    default = 5

class GearLockMode(Choice):
    """
    Prevent gear from being used until it is unlocked
    Full: Armor, Accessories, and Weapons are unlocked independently
    Unified: All gear types are unlocked with a single item
    """

    display_name = "Gear Lock"

    option_full = 0
    option_unified = 1
    option_off = 2

    default = option_unified

class GearRarityMode(Choice):
    """
    How to handle different rarities of gear for gear lock.
    Separate: Each gear rarity (unique, rare, legendary) is unlocked separately
    Single: All gear rarities are unlocked with a single item
    Progressive: Gear rarities are unlocked progressively up to the current max level
    - (Normal -> Unique -> Rare -> Legendary+)
    """

    display_name = "Gear Rarity Mode"

    option_separate = 0
    option_single = 1
    option_progressive = 2

    default = option_single

class StartingGearLevel(Range):
    """
    Initial max gear level.
    """

    display_name = "Starting Gear Level"

    range_start = 1
    range_end = 120

    default = 1

class GearLevelIncrement(Range):
    """
    How much to increase max gear level each item
    """

    display_name = "Gear Level Increment"

    range_start = 1
    range_end = 20
    default = 5

class ExtraGearLevels(Range):
    """
    Number of filler items to convert to extra max gear level items per gear type (armor, accessories, weapons).
    Not all of these are guaranteed to be added, depending on item and location counts during generation.
    """

    display_name = "Extra Gear Level Items"

    range_start = 0
    range_end = 25
    default = 3

# --- Check Options ---

class QuestChecks(Toggle):
    """
    Earn items for completing quests.
    Check Count: High
    """

    display_name = "Questsanity"

    default = True

class MiniQuestChecks(Toggle):
    """
    Earn items for completing mini-quests.
    Check Count: Low
    """

    display_name = "Mini-Questsanity"

    default = True

class CaveChecks(Toggle):
    """
    Earn items for completing caves.
    Check Count: High
    """

    display_name = "Cavesanity"

    default = True

class DungeonChecks(Toggle):
    """
    Earn items for completing dungeons.
    Check Count: Low
    """

    display_name = "Dungeonsanity"

    default = True

class CorruptedDungeonChecks(Toggle):
    """
    Earn items for completing corrupted dungeons.
    Check Count: Very Low
    """

    display_name = "Corrupted Dungeonsanity"

    default = False

class LevelChecks(Toggle):
    """
    Earn items for leveling up.
    Check Count: Medium
    """

    display_name = "Levelsanity"

    default = True

class TerritoryChecks(Toggle):
    """
    Earn items for visiting territories (regions) for the first time.
    Check Count: Very High
    """

    display_name = "Territorysanity"

    default = True

class SecretChecks(Toggle):
    """
    Earn items for discovering secret discoveries.
    Check Count: Medium
    """

    display_name = "Secretsanity"

    default = True

class RaidChecks(Toggle):
    """
    Earn items for completing unique raids.
    Warning: Requires interaction with other players to raid
    Check Count: Very Low
    """

    display_name = "Raidsanity"

    default = False

class LootrunChecks(Toggle):
    """
    Earn items for completing unique lootruns.
    Check Count: Very Low
    """

    display_name = "Lootrunsanity"

    default = False

class TimeTrialChecks(Toggle):
    """
    Earn items for completing time trials.
    Check Count: Very Low
    """

    display_name = "Time Trialsanity"

    default = True

# --- QOL Options ---

class EarlyTerritoryLevels(Range):
    """
    How many levels below the territory's recommended level
    needed for territory to be considered in-logic.
    """

    display_name = "Early Territory Access"

    range_start = 1
    range_end = 20
    default = 5


class LogicalLevels(Toggle):
    """
    Whether certain levels should require access to later-game areas.
    Disabling this could lead to having to grind a lot of levels.
    """

    display_name = "Logical Levels"

    default = True

class LogicalGearLevels(Toggle):
    """
    Whether certain levels should require access
    to a minimum level of gear.
    Disabling this could lead to being underpowered throughout the game.
    """

    display_name = "Logical Gear Levels"

    default = True

class LogicalGrindSpots(Toggle):
    """
    Whether certain levels should require
    access to a xp grind spot.
    Disabling this could lead to grinding xp at suboptimal locations.
    """

    display_name = "Logical Grind Spots"

    default = True

class LogicalMounts(Toggle):
    """
    Whether certain levels should require
    access to mounts.
    """

    display_name = "Logical Mounts"

    default = True

class DungeonQuests(Toggle):
    """
    Whether dungeons require their respective quests to be completed.
    """

    display_name = "Dungeon Quests"

    default = True

# --- Trap Options ---

class TrapChance(Range):
    """
    Percent of 'Nothing' filler items to replace with traps.
    """

    display_name = "Trap Percent"

    range_start = 0
    range_end = 100
    default = 50

class FreezeTrapWeight(Range):
    """
    Relative weight of freeze traps.
    Freeze trap: Freezes player movement.
    """

    display_name = "Freeze Trap Weight"

    range_start = 0
    range_end = 100
    default = 3

class DazeTrapWeight(Range):
    """
    Relative weight of daze traps.
    Daze trap: Disables player attacks/spells.
    """

    display_name = "Daze Trap Weight"

    range_start = 0
    range_end = 100
    default = 3

class BlindTrapWeight(Range):
    """
    Relative weight of blind traps.
    Blind trap: Blacks out the entire screen.
    """

    display_name = "Blind Trap Weight"

    range_start = 0
    range_end = 100
    default = 3

class KillTrapWeight(Range):
    """
    Relative weight of kill traps.
    Kill trap: Immediately kills the player.
    """

    display_name = "Kill Trap Weight"

    range_start = 0
    range_end = 100
    default = 1

class TrapDuration(Range):
    """
    Number of seconds for freeze, daze, and blind traps to take effect.
    """

    display_name = "Trap Duration"

    range_start = 1
    range_end = 120
    default = 15

# --- Miscellaneous Options ---

class DeathLink(Toggle):
    """
    Enable death link.
    """

    display_name = "Death Link"

    default = False

@dataclass
class WynncraftOptions(PerGameCommonOptions):
    # Goal Options
    goal_type: GoalType
    goal_level: GoalLevel
    goal_dungeon: GoalDungeon
    goal_quest: GoalQuest
    goal_raid: GoalRaid
    extra_content_levels: ExtraContentLevels

    # Region Lock Options
    region_lock_mode: RegionLockMode
    starting_route: StartingRoute
    locked_region_enforcement: LockedRegionEnforcement
    locked_region_countdown: LockedRegionCountdown

    # Progression Options
    starting_max_level: StartingMaxLevel
    level_increment: LevelIncrement
    extra_max_levels: ExtraMaxLevels
    gear_lock_mode: GearLockMode
    gear_rarity_mode: GearRarityMode
    starting_gear_level: StartingGearLevel
    gear_level_increment: GearLevelIncrement
    extra_gear_levels: ExtraGearLevels

    # Check Options
    quest_checks: QuestChecks
    mini_quest_checks: MiniQuestChecks
    cave_checks: CaveChecks
    dungeon_checks: DungeonChecks
    corrupted_dungeon_checks: CorruptedDungeonChecks
    level_checks: LevelChecks
    territory_checks: TerritoryChecks
    secret_checks: SecretChecks
    raid_checks: RaidChecks
    lootrun_checks: LootrunChecks
    time_trial_checks: TimeTrialChecks

    # QOL Options
    early_territory_levels: EarlyTerritoryLevels
    logical_levels: LogicalLevels
    logical_gear_levels: LogicalGearLevels
    logical_grind_spots: LogicalGrindSpots
    logical_mounts: LogicalMounts
    dungeon_quests: DungeonQuests

    # Trap Options
    trap_chance: TrapChance
    freeze_trap_weight: FreezeTrapWeight
    daze_trap_weight: DazeTrapWeight
    blind_trap_weight: BlindTrapWeight
    kill_trap_weight: KillTrapWeight
    trap_duration: TrapDuration

    # Misc Options
    death_link: DeathLink


option_groups = [
    OptionGroup(
        "Goal Options",
        [GoalType, GoalLevel, GoalDungeon, GoalQuest, GoalRaid, ExtraContentLevels]
    ),
    OptionGroup(
        "Region Lock Options",
        [RegionLockMode, StartingRoute, LockedRegionEnforcement, LockedRegionCountdown],
    ),
    OptionGroup(
        "Progression Options",
        [StartingMaxLevel, LevelIncrement, ExtraMaxLevels, GearLockMode, GearRarityMode, StartingGearLevel, GearLevelIncrement, ExtraGearLevels]
    ),
    OptionGroup(
        "Check Options",
        [QuestChecks, MiniQuestChecks, CaveChecks, DungeonChecks, CorruptedDungeonChecks, LevelChecks, TerritoryChecks, SecretChecks, RaidChecks, LootrunChecks, TimeTrialChecks]
    ),
    OptionGroup(
        "QOL Options",
        [EarlyTerritoryLevels, LogicalLevels, LogicalGearLevels, LogicalGrindSpots, LogicalMounts, DungeonQuests]
    ),
    OptionGroup(
        "Trap Options",
        [TrapChance, FreezeTrapWeight, DazeTrapWeight, BlindTrapWeight, KillTrapWeight, TrapDuration]
    ),
    OptionGroup(
        "Miscellaneous Options",
        [DeathLink]
    )
]

option_presets = {}
