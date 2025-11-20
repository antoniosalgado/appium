import unittest
from unittest.mock import patch, MagicMock
import os
from test_scripts.component_finder import ComponentFinder

class TestComponentFinder(unittest.TestCase):
    def setUp(self):
        """Set up the test environment for the ComponentFinder."""
        # Define a dummy directory for template images
        self.dummy_template_dir = os.path.join('unit_tests', 'dummy_template_images')

        # Ensure the dummy directory exists and is empty
        if not os.path.exists(self.dummy_template_dir):
            os.makedirs(self.dummy_template_dir)

        # Create a dummy template file
        with open(os.path.join(self.dummy_template_dir, 'login_button.png'), 'w') as f:
            f.write('dummy image data')

        self.component_finder = ComponentFinder(template_dir=self.dummy_template_dir)

    def tearDown(self):
        """Clean up the test environment."""
        dummy_file = os.path.join(self.dummy_template_dir, 'login_button.png')
        if os.path.exists(dummy_file):
            os.remove(dummy_file)
        if os.path.exists(self.dummy_template_dir):
            os.rmdir(self.dummy_template_dir)

    @patch('os.listdir')
    def test_find_component_image(self, mock_listdir):
        """Test that the component finder can find a component image."""
        # Configure the mock to return our dummy template file
        mock_listdir.return_value = ['login_button.png']

        # Test finding the component
        component_path = self.component_finder.find_component_image('login')

        # Verify the correct path is returned
        self.assertIsNotNone(component_path)
        self.assertEqual(component_path, os.path.join(self.dummy_template_dir, 'login_button.png'))

    @patch('cv2.imread')
    @patch('cv2.matchTemplate')
    @patch('cv2.minMaxLoc')
    def test_find_component_on_screen(self, mock_minMaxLoc, mock_matchTemplate, mock_imread):
        """Test finding a component on the screen using template matching."""
        # Mock the return values of the OpenCV functions
        mock_imread.return_value = MagicMock()
        mock_matchTemplate.return_value = MagicMock()
        mock_minMaxLoc.return_value = (0, 0.9, (0, 0), (100, 200)) # min_val, max_val, min_loc, max_loc

        # We need to ensure find_component_image returns a valid path
        with patch.object(self.component_finder, 'find_component_image', return_value='dummy_path.png'):
            location = self.component_finder.find_component_on_screen('dummy_screenshot.png', 'login')
            self.assertEqual(location, (100, 200))

if __name__ == '__main__':
    unittest.main()
