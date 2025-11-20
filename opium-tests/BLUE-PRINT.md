# Opium Automation Framework Blueprint

## 1. Project Overview

**Opium** is a cross-platform mobile automation framework designed for autonomous testing of iOS and Android applications. It leverages Appium, computer vision, and natural language processing to identify UI components, execute end-to-end tests, and rank user scenarios for regression testing.

**Core Features:**
- **Autonomous Component Finding:** Uses image templates and NLP to find UI elements based on natural language descriptions.
- **Scenario Ranking:** Tracks user journeys and ranks them by frequency to prioritize regression tests.
- **Cross-Platform:** Designed to run on both Linux and Windows environments.
- **Visual Feedback:** Generates visual reports of test execution with screenshots and component highlighting.
- **HTML Reporting:** Creates comprehensive HTML reports with test results, screenshots, and scenario rankings.

## 2. Architecture

The framework is built around a central Python test runner (`run_test.py`) that orchestrates the entire testing process.

- **`run_test.py`:** The main entry point for the framework. This script handles:
    - Creating and launching the Android Virtual Device (AVD).
    - Starting and stopping the Appium server.
    - Running the Pytest test suite.
- **`test_scripts/`:** Contains the core Python modules of the framework:
    - **`component_finder.py`:** A class that uses OpenCV and NLTK to find UI components on the screen based on image templates and natural language descriptions.
    - **`scenario_tracker.py`:** A class that logs user actions to a file and provides methods for ranking scenarios by frequency.
    - **`e2e_test.py`:** The main end-to-end test suite, written using the `unittest` framework.
- **`template_images/`:** A directory containing the image templates used by the `ComponentFinder` to identify UI elements.
- **`logs/`:** A directory where the Appium server logs and scenario tracker logs are stored.
- **`reports/`:** A directory where the HTML test reports and visual feedback screenshots are saved.

## 3. Dependencies

The framework relies on a combination of Python and Node.js packages.

### 3.1. Python Dependencies (`requirements.txt`)

- **`Appium-Python-Client`:** The official Python client for Appium.
- **`nltk`:** The Natural Language Toolkit, used for synonym matching in the `ComponentFinder`.
- **`opencv-python-headless`:** A headless version of OpenCV, used for template matching in the `ComponentFinder`.

### 3.2. Node.js Dependencies (`package.json`)

- **`appium`:** The Appium server.
- **`appium-uiautomator2-driver`:** The Appium driver for Android.
- **`appium-plugin-images`:** The Appium plugin for image-based testing.

### 3.3. System Dependencies

- **Android SDK:** The Android Software Development Kit, required for building and running Android applications. The framework is configured to use the command-line tools.

## 4. Setup Instructions

These instructions will guide you through setting up the Opium framework on your local machine.

### 4.1. Prerequisites

- **Python 3.10+:** Ensure you have a recent version of Python installed.
- **Node.js 16+:** Ensure you have a recent version of Node.js and npm installed.
- **Java 11+:** The Android SDK requires a compatible version of the Java Development Kit (JDK).

### 4.2. Installation

1.  **Clone the Repository:**
    ```bash
    git clone <repository_url>
    cd opium-tests
    ```

2.  **Install Python Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Install Node.js Dependencies:**
    ```bash
    npm install
    ```

4.  **Install Appium Drivers and Plugins:**
    ```bash
    npx appium driver install uiautomator2
    npx appium plugin install images
    ```

5.  **Download and Set Up the Android SDK:**
    - The `run_test.py` script will automatically download and install the Android SDK to the `opium-tests/android-sdk` directory. No manual setup is required.

## 5. Running Tests

To run the end-to-end test suite, simply execute the `run_test.py` script:

```bash
python run_test.py
```

This will:
1.  Create an Android Virtual Device (AVD) named "opium_avd".
2.  Launch the emulator in the background.
3.  Start the Appium server.
4.  Run the `e2e_test.py` test suite.
5.  Stop the Appium server and the emulator.

## 6. Communication Dictionary Lookup

To make the framework easier to maintain and to avoid redundant implementations, we will use a simple communication dictionary lookup system. This will be implemented as a JSON file (`communication_dictionary.json`) that maps natural language terms to specific component names or test IDs.

**Example `communication_dictionary.json`:**

```json
{
  "login_button": "btn_login",
  "username_field": "txt_username",
  "password_field": "txt_password",
  "welcome_message": "lbl_welcome"
}
```

The `ComponentFinder` will be updated to use this dictionary to resolve component names, making the tests more readable and easier to update.
