import os
import subprocess
import time
import sys
import argparse
from test_scripts.reporting import HTMLReporter
from test_scripts.scenario_tracker import ScenarioTracker

def run_full_mode():
    """Runs the full end-to-end UI tests."""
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

    print("Creating AVD...")
    avd_create_process = subprocess.Popen(
        [avd_manager, 'create', 'avd', '-n', 'opium_avd', '-k', "system-images;android-30;google_apis;x86_64"],
        env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    avd_create_process.communicate(input=b'no\n')
    print("AVD created.")

    print("Killing adb server...")
    subprocess.run([adb, 'kill-server'])

    print("Starting emulator...")
    emulator_process = subprocess.Popen(
        [emulator, '-avd', 'opium_avd', '-no-window', '-no-snapshot', '-no-boot-anim', '-verbose'],
        env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    time.sleep(60)

    print("Checking for connected devices...")
    subprocess.run([adb, 'devices'])

    print("Starting Appium server...")
    with open(appium_log_path, 'w') as appium_log:
        appium_process = subprocess.Popen(
            [appium_executable], env=env, stdout=appium_log, stderr=subprocess.STDOUT
        )
    time.sleep(15)

    test_results = {}
    try:
        print("Running Python test script...")
        test_process = subprocess.run(
            [sys.executable, test_script_path], env=env, check=False
        )
        test_results['test_login_scenario'] = 'Pass' if test_process.returncode == 0 else 'Fail'
        print("Test script finished.")
    except Exception as e:
        print(f"Test script failed with an exception: {e}")
        test_results['test_login_scenario'] = 'Fail'
    finally:
        print("Stopping Appium server...")
        appium_process.terminate()
        appium_process.wait()
        print("Stopping emulator...")
        emulator_process.terminate()
        emulator_process.wait()

    print("Generating HTML report...")
    screenshots = [os.path.join(report_dir, f) for f in os.listdir(report_dir) if f.endswith('.png')]
    scenario_tracker = ScenarioTracker()
    ranked_scenarios_data = scenario_tracker.rank_scenarios()
    ranked_scenarios = [(s, c, scenario_tracker.get_scenario_priority(s)) for s, c in ranked_scenarios_data]

    reporter = HTMLReporter(report_dir=report_dir)
    reporter.generate_report(test_results, screenshots, ranked_scenarios)

def run_mock_mode(env):
    """Runs the headless unit tests."""
    print("Running unit tests in mock mode...")
    project_dir = os.path.dirname(os.path.abspath(__file__))
    test_dir = os.path.join(project_dir, 'unit_tests')

    # Forcefully add site-packages to the python path
    site_packages = os.path.join(os.path.dirname(sys.executable), '..', 'lib', f'python{sys.version_info.major}.{sys.version_info.minor}', 'site-packages')
    env['PYTHONPATH'] = f"{project_dir}{os.pathsep}{site_packages}{os.pathsep}{env.get('PYTHONPATH', '')}"

    print("--- Subprocess sys.path ---")
    subprocess.run([sys.executable, '-c', 'import sys; print(sys.path)'], env=env)
    print("---------------------------")

    try:
        subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', test_dir], env=env, check=True)
        print("Unit tests finished successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Unit tests failed with return code {e.returncode}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Opium test framework.")
    parser.add_argument(
        '--mode',
        choices=['full', 'mock'],
        default='mock',
        help="The mode to run the tests in. 'full' runs the end-to-end UI tests, while 'mock' runs the headless unit tests."
    )
    args = parser.parse_args()

    project_dir = os.path.dirname(os.path.abspath(__file__))
    env = os.environ.copy()
    python_path = env.get('PYTHONPATH', '')
    env['PYTHONPATH'] = f"{project_dir}{os.pathsep}{python_path}"

    if args.mode == 'full':
        run_full_mode()
    else:
        run_mock_mode(env)
