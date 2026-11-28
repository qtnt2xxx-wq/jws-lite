import os
import sys
import argparse
import json

def scan_code(target_dir="."):
    issues = []
    suspicious_patterns = ["password =", "api_key =", "secret =", "eval(", "exec("]
    
    for root, dirs, files in os.walk(target_dir):
        if ".git" in dirs:
            dirs.remove(".git")
        for file in files:
            if file.endswith(".py"):
                path = os.path.join(root, file)
                try:
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        for idx, line in enumerate(f, 1):
                            for pattern in suspicious_patterns:
                                if pattern in line.lower():
                                    issues.append({
                                        "file": path,
                                        "line": idx,
                                        "pattern": pattern,
                                        "content": line.strip()
                                    })
                except Exception as e:
                    pass
    return issues

def generate_html_report(issues, output_path="security_report.html"):
    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>BoxSecure Enterprise Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f4f6f9; color: #333; }}
        h1 {{ color: #2c3e50; }}
        .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 20px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
        th, td {{ padding: 12px; border-bottom: 1px solid #ddd; text-align: left; }}
        th {{ background: #34495e; color: white; }}
        .badge {{ background: #e74c3c; color: white; padding: 4px 8px; border-radius: 4px; font-size: 12px; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>BoxSecure Security Report</h1>
        <p>Total issues detected: <strong>{len(issues)}</strong></p>
    </div>
    <div class="card">
        <table>
            <tr><th>File</th><th>Line</th><th>Pattern</th><th>Snippet</th></tr>
"""
    for i in issues:
        html += f"<tr><td>{i['file']}</td><td>{i['line']}</td><td><span class='badge'>{i['pattern']}</span></td><td><code>{i['content']}</code></td></tr>\n"
    html += """        </table>
    </div>
</body>
</html>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

def init_workflow():
    workflow_dir = ".github/workflows"
    os.makedirs(workflow_dir, exist_ok=True)
    workflow_content = """name: BoxSecure Security Scan

on: [push, pull_request]

jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install .
      - name: Run BoxSecure Scan
        run: boxsecure --scan . --html report.html
"""
    with open(os.path.join(workflow_dir, "boxsecure.yml"), "w") as f:
        f.write(workflow_content)
    print("GitHub Actions workflow initialized at .github/workflows/boxsecure.yml")

def main():
    parser = argparse.ArgumentParser(description="BoxSecure Enterprise Scanner")
    parser.add_argument("--scan", default=".", help="Directory to scan")
    parser.add_argument("--json", help="Export json report")
    parser.add_argument("--html", help="Export html report")
    parser.add_argument("--init-workflow", action="store_true", help="Init GitHub workflow")
    
    args = parser.parse_args()
    
    if args.init_workflow:
        init_workflow()
        return

    issues = scan_code(args.scan)
    print(f"Scan completed. Found {len(issues)} potential issues.")
    
    if args.json:
        with open(args.json, "w") as f:
            json.dump(issues, f, indent=2)
        print(f"JSON report saved to {args.json}")
        
    if args.html:
        generate_html_report(issues, args.html)
        print(f"HTML report saved to {args.html}")

if __name__ == "__main__":
    main()
