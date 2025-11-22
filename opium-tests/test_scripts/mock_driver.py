import numpy as np
import cv2
import os

class MockDriver:
    """A mock Appium WebDriver for running tests without a real device."""

    def __init__(self):
        """Initializes the MockDriver."""
        print("Initialized MockDriver.")

    def save_screenshot(self, filepath):
        """Creates a dummy screenshot file to simulate capturing a screenshot."""
        try:
            # Define image dimensions
            height, width = 1920, 1080

            # Create a simple black image with a timestamp
            img = np.zeros((height, width, 3), np.uint8)
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            cv2.putText(img, f"Mock Screenshot: {timestamp}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

            # Ensure the directory for the screenshot exists
            directory = os.path.dirname(filepath)
            if not os.path.exists(directory):
                os.makedirs(directory)

            # Save the dummy screenshot
            cv2.imwrite(filepath, img)
            print(f"MockDriver: Saved dummy screenshot to {filepath}")
            return True
        except Exception as e:
            print(f"MockDriver Error: Failed to save dummy screenshot: {e}")
            return False

    def quit(self):
        """Simulates quitting the driver session."""
        print("MockDriver: quit() called.")

# This is needed to import the class correctly in other files
import time
