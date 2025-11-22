import unittest
import os
from test_scripts.visual_feedback import VisualFeedback
from test_scripts.mock_driver import MockDriver

class TestVisualFeedback(unittest.TestCase):
    def setUp(self):
        """Set up the test environment for the VisualFeedback."""
        self.dummy_report_dir = os.path.join('unit_tests', 'dummy_reports')
        if not os.path.exists(self.dummy_report_dir):
            os.makedirs(self.dummy_report_dir)
        self.visual_feedback = VisualFeedback(report_dir=self.dummy_report_dir)
        self.mock_driver = MockDriver()

    def tearDown(self):
        """Clean up the test environment."""
        for f in os.listdir(self.dummy_report_dir):
            os.remove(os.path.join(self.dummy_report_dir, f))
        if os.path.exists(self.dummy_report_dir):
            os.rmdir(self.dummy_report_dir)

    def test_capture_and_highlight(self):
        """Test that a screenshot is captured and a component is highlighted."""
        # Define a dummy component location
        component_location = (100, 200)
        component_name = "test_component"

        # Capture and highlight the component
        screenshot_path = self.visual_feedback.capture_and_highlight(
            self.mock_driver, component_location, component_name
        )

        # Verify that the screenshot was saved
        self.assertIsNotNone(screenshot_path)
        self.assertTrue(os.path.exists(screenshot_path))

if __name__ == '__main__':
    unittest.main()
