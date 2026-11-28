# BoxSecure CLI - Enterprise Edition v2.0
## Overview
BoxSecure CLI is a lightweight Python static code analysis tool designed to scan repositories for hardcoded secrets, API keys, credentials, and common security anti-patterns.

## Features
- **Secret Scanning**: Detects AWS keys, GitHub tokens, Private Keys, Database credentials, etc.
- **AST Security Checks**: Identifies unsafe functions (`eval`, `exec`, `os.system`) in Python.
- **HTML Reporting**: Generates clean, responsive HTML security reports.
- **CI/CD Integration**: Automatically bootstraps GitHub Actions workflows.

## Installation
```bash
pip install .
```

## Usage
```python
from boxsecure import scan_code, generate_html_report

issues = scan_code(".")
generate_html_report(issues, "security_report.html")
```
