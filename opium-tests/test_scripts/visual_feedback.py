import os
import cv2
import time

class VisualFeedback:
    def __init__(self, report_dir='reports'):
        self.report_dir = report_dir
        if not os.path.exists(self.report_dir):
            os.makedirs(self.report_dir)

    def capture_and_highlight(self, driver, component_location, component_name):
        """
        Captures a screenshot, highlights the specified component, and saves the image.
        """
        if not component_location:
            return

        # Generate a unique filename for the screenshot
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        screenshot_path = os.path.join(self.report_dir, f"{timestamp}_{component_name}.png")

        # Capture the screenshot
        driver.save_screenshot(screenshot_path)

        # Load the screenshot and draw a rectangle around the component
        screenshot = cv2.imread(screenshot_path)
        x, y = component_location
        # For now, we'll assume a fixed size for the component
        w, h = 100, 50
        cv2.rectangle(screenshot, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Add a label to the component
        cv2.putText(screenshot, component_name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Save the modified screenshot
        cv2.imwrite(screenshot_path, screenshot)
        print(f"Saved screenshot with highlighted component to: {screenshot_path}")

        return screenshot_path
