import os
from collections import Counter

class ScenarioTracker:
    def __init__(self, log_dir='logs'):
        self.log_dir = log_dir
        self.log_file = os.path.join(self.log_dir, 'user_scenarios.log')
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)

    def log_action(self, action):
        """Logs a user action to the scenario log file."""
        with open(self.log_file, 'a') as f:
            f.write(f"{action}\n")

    def rank_scenarios(self):
        """
        Analyzes the scenario log to identify and rank the most frequent user scenarios.
        """
        try:
            with open(self.log_file, 'r') as f:
                scenarios = [line.strip() for line in f.readlines()]

            # Count the occurrences of each scenario
            scenario_counts = Counter(scenarios)

            # Rank scenarios by frequency (most common first)
            ranked_scenarios = scenario_counts.most_common()

            return ranked_scenarios
        except FileNotFoundError:
            return []

    def get_scenario_priority(self, scenario):
        """
        Assigns a priority score (1-10) to a scenario based on its frequency.
        """
        ranked_scenarios = self.rank_scenarios()
        total_scenarios = len(ranked_scenarios)

        for i, (scen, count) in enumerate(ranked_scenarios):
            if scen == scenario:
                # Simple priority calculation (higher rank = higher priority)
                priority = 10 - int((i / total_scenarios) * 10)
                return max(1, min(10, priority))

        return 1 # Default priority for new or infrequent scenarios
