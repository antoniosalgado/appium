import os
import time

class HTMLReporter:
    def __init__(self, report_dir='reports'):
        self.report_dir = report_dir
        self.report_file = os.path.join(self.report_dir, 'test_report.html')

    def generate_report(self, test_results, screenshots, ranked_scenarios):
        """
        Generates a comprehensive HTML report.
        """
        html = f"""
        <html>
        <head>
            <title>Opium Test Report</title>
            <style>
                body {{ font-family: sans-serif; }}
                h1, h2 {{ color: #333; }}
                table {{ border-collapse: collapse; width: 100%; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; }}
                th {{ background-color: #f2f2f2; }}
                .screenshot {{ max-width: 300px; }}
            </style>
        </head>
        <body>
            <h1>Opium Test Report</h1>
            <p><strong>Date:</strong> {time.strftime("%Y-%m-%d %H:%M:%S")}</p>

            <h2>Test Results</h2>
            <table>
                <tr>
                    <th>Test Case</th>
                    <th>Result</th>
                </tr>
                {''.join([f'<tr><td>{test}</td><td>{result}</td></tr>' for test, result in test_results.items()])}
            </table>

            <h2>Screenshots</h2>
            <div>
                {''.join([f'<img src="{screenshot}" class="screenshot">' for screenshot in screenshots])}
            </div>

            <h2>Scenario Rankings</h2>
            <table>
                <tr>
                    <th>Scenario</th>
                    <th>Frequency</th>
                    <th>Priority</th>
                </tr>
                {''.join([f'<tr><td>{scenario}</td><td>{count}</td><td>{priority}</td></tr>' for scenario, count, priority in ranked_scenarios])}
            </table>
        </body>
        </html>
        """
        with open(self.report_file, 'w') as f:
            f.write(html)
        print(f"Generated HTML report at: {self.report_file}")
