import unittest
import os
from test_scripts.scenario_tracker import ScenarioTracker

class TestScenarioTracker(unittest.TestCase):
    def setUp(self):
        """Set up the test environment for the ScenarioTracker."""
        self.dummy_log_dir = os.path.join('unit_tests', 'dummy_logs')
        if not os.path.exists(self.dummy_log_dir):
            os.makedirs(self.dummy_log_dir)
        self.scenario_tracker = ScenarioTracker(log_dir=self.dummy_log_dir)

    def tearDown(self):
        """Clean up the test environment."""
        if os.path.exists(self.scenario_tracker.log_file):
            os.remove(self.scenario_tracker.log_file)
        if os.path.exists(self.dummy_log_dir):
            os.rmdir(self.dummy_log_dir)

    def test_log_action_and_rank_scenarios(self):
        """Test that actions are logged and scenarios are ranked correctly."""
        # Log some actions
        self.scenario_tracker.log_action("start_app")
        self.scenario_tracker.log_action("tap_login")
        self.scenario_tracker.log_action("start_app") # Duplicate action

        # Rank the scenarios
        ranked_scenarios = self.scenario_tracker.rank_scenarios()

        # Verify the ranking
        self.assertEqual(len(ranked_scenarios), 2)
        self.assertEqual(ranked_scenarios[0], ("start_app", 2))
        self.assertEqual(ranked_scenarios[1], ("tap_login", 1))

    def test_get_scenario_priority(self):
        """Test the priority calculation for scenarios."""
        # Log actions to create a ranking
        self.scenario_tracker.log_action("scenario_a")
        self.scenario_tracker.log_action("scenario_a")
        self.scenario_tracker.log_action("scenario_b")

        # Get priorities
        priority_a = self.scenario_tracker.get_scenario_priority("scenario_a")
        priority_b = self.scenario_tracker.get_scenario_priority("scenario_b")
        priority_c = self.scenario_tracker.get_scenario_priority("scenario_c") # New scenario

        # Verify priorities (higher frequency = higher priority)
        self.assertGreater(priority_a, priority_b)
        self.assertEqual(priority_c, 1) # Default priority for new scenarios

if __name__ == '__main__':
    unittest.main()
