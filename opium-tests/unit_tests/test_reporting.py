import unittest
import os
from test_scripts.reporting import HTMLReporter

class TestHTMLReporter(unittest.TestCase):
    def setUp(self):
        """Set up the test environment for the HTMLReporter."""
        self.dummy_report_dir = os.path.join('unit_tests', 'dummy_reports')
        if not os.path.exists(self.dummy_report_dir):
            os.makedirs(self.dummy_report_dir)
        self.reporter = HTMLReporter(report_dir=self.dummy_report_dir)

    def tearDown(self):
        """Clean up the test environment."""
        if os.path.exists(self.reporter.report_file):
            os.remove(self.reporter.report_file)
        if os.path.exists(self.dummy_report_dir):
            os.rmdir(self.dummy_report_dir)

    def test_generate_report(self):
        """Test that an HTML report is generated correctly."""
        # Define some dummy data
        test_results = {'test_login': 'Pass', 'test_logout': 'Fail'}
        screenshots = ['screenshot1.png', 'screenshot2.png']
        ranked_scenarios = [('login_flow', 10, 9), ('logout_flow', 5, 5)]

        # Generate the report
        self.reporter.generate_report(test_results, screenshots, ranked_scenarios)

        # Verify that the report was created
        self.assertTrue(os.path.exists(self.reporter.report_file))

        # Verify the content of the report (simple check)
        with open(self.reporter.report_file, 'r') as f:
            content = f.read()
        self.assertIn('<h1>Opium Test Report</h1>', content)
        self.assertIn('<td>test_login</td><td>Pass</td>', content)
        self.assertIn('<img src="screenshot1.png"', content)
        self.assertIn('<td>login_flow</td><td>10</td><td>9</td>', content)

if __name__ == '__main__':
    unittest.main()
