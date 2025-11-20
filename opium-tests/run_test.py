import os
import subprocess
import time
import sys
from test_scripts.reporting import HTMLReporter
from test_scripts.scenario_tracker import ScenarioTracker

def run_tests():
    """
    Creates an AVD, starts the emulator and Appium server, runs the end-to-end tests,
    and then stops the server and emulator. This script is designed to be cross-platform.
    """
    project_dir = os.path.dirname(os.path.abspath(__file__))
    android_sdk_root = os.path.join(project_dir, 'android-sdk')
    avd_manager = os.path.join(android_sdk_root, 'cmdline-tools', 'latest', 'bin', 'avdmanager')
    emulator = os.path.join(android_sdk_root, 'emulator', 'emulator')
    adb = os.path.join(android_sdk_root, 'platform-tools', 'adb')
    appium_executable = os.path.join(project_dir, 'node_modules', '.bin', 'appium')
    appium_log_path = os.path.join(project_dir, 'appium.log')
    test_script_path = os.path.join(project_dir, 'test_scripts', 'e2e_test.py')
    report_dir = os.path.join(project_dir, 'reports')

    env = os.environ.copy()
    python_path = env.get('PYTHONPATH', '')
    env['PYTHONPATH'] = f"{project_dir}{os.pathsep}{python_path}"
    env['ANDROID_HOME'] = android_sdk_root
    env['ANDROID_SDK_ROOT'] = android_sdk_root
    env['APPIUM_HOME'] = project_dir

    # Create the AVD
    print("Creating AVD...")
    avd_create_process = subprocess.Popen(
        [avd_manager, 'create', 'avd', '-n', 'opium_avd', '-k', "system-images;android-30;google_apis;x86_64"],
        env=env,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    avd_create_process.communicate(input=b'no\n')
    print("AVD created.")

    # Kill adb server
    print("Killing adb server...")
    subprocess.run([adb, 'kill-server'])

    # Start the emulator
    print("Starting emulator...")
    emulator_process = subprocess.Popen(
        [emulator, '-avd', 'opium_avd', '-no-window', '-no-snapshot', '-no-boot-anim', '-verbose'],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    time.sleep(60) # Wait for emulator to boot

    # Check for connected devices
    print("Checking for connected devices...")
    subprocess.run([adb, 'devices'])

    # Start the Appium server
    print("Starting Appium server...")
    with open(appium_log_path, 'w') as appium_log:
        appium_process = subprocess.Popen(
            [appium_executable],
            env=env,
            stdout=appium_log,
            stderr=subprocess.STDOUT
        )
    time.sleep(15)

    test_results = {}
    try:
        # Run the test script
        print("Running Python test script...")
        test_process = subprocess.run(
            [sys.executable, test_script_path],
            env=env,
            check=False # We'll handle the pass/fail in the reporter
        )
        if test_process.returncode == 0:
            test_results['test_login_scenario'] = 'Pass'
        else:
            test_results['test_login_scenario'] = 'Fail'
        print("Test script finished.")
    except Exception as e:
        print(f"Test script failed with an exception: {e}")
        test_results['test_login_scenario'] = 'Fail'
    finally:
        # Stop everything
        print("Stopping Appium server...")
        appium_process.terminate()
        appium_process.wait()
        print("Stopping emulator...")
        emulator_process.terminate()
        emulator_process.wait()

    # Generate the report
    print("Generating HTML report...")
    screenshots = [os.path.join(report_dir, f) for f in os.listdir(report_dir) if f.endswith('.png')]
    scenario_tracker = ScenarioTracker()
    ranked_scenarios_data = scenario_tracker.rank_scenarios()
    ranked_scenarios = []
    for scenario, count in ranked_scenarios_data:
        priority = scenario_tracker.get_scenario_priority(scenario)
        ranked_scenarios.append((scenario, count, priority))

    reporter = HTMLReporter(report_dir=report_dir)
    reporter.generate_report(test_results, screenshots, ranked_scenarios)

if __name__ == "__main__":
    run_tests()
