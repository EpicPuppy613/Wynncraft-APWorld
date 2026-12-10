from Options import OptionError
from worlds.wynncraft.test.bases import WynncraftTestBase, WynncraftTestNoDefaultBase


class TestGoalRaidChoice(WynncraftTestBase):
    options = {
        "goal_type": "raid",
        "goal_raid": "onol"
    }

    def test_goal_raid_choice_matches(self):
        self.assertEqual(self.world.goal_raid, "Complete: Orphion's Nexus of Light", "Goal raid must be 'Complete: Orphion's Nexus of Light'")

    def test_goal_raid_choice_level(self):
        self.assertEqual(self.world.max_level, 79, "Goal level must be 79")


class TestGoalRaidName(WynncraftTestBase):
    options = {
        "goal_type": "raid",
        "goal_raid": "Nest of the Grootslangs"
    }

    def test_goal_raid_name_matches(self):
        self.assertEqual(self.world.goal_raid, "Complete: Nest of the Grootslangs", "Goal raid must be 'Complete: Nest of the Grootslangs'")

    def test_goal_raid_name_level(self):
        self.assertEqual(self.world.max_level, 54, "Goal level must be 54")


class TestGoalRaidInvalid(WynncraftTestNoDefaultBase):
    options = {
        "goal_type": "raid",
        "goal_raid": "some raid that i made up idk"
    }

    auto_construct = False

    def test_invalid_raid_raises_error(self):
        self.assertRaises(OptionError, self.world_setup)