import re
import sys
import json
import os

PATTERNS = {
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "Private Key": r"-----BEGIN (RSA|PRIVATE) KEY-----",
    "Generic API Secret": r"(api[_-]?key|secret[_-]?key|access[_-]?token)['\"]?\s*[:=]\s*['\"]([a-zA-Z0-9_\-]{16,})['\"]",
    "Slack Token": r"xox[baprs]-[0-9a-zA-Z]{10,48}"
}

def scan_text(text):
    findings = []
    for name, pattern in PATTERNS.items():
        matches = re.finditer(pattern, text, re.IGNORECASE)
        for m in matches:
            findings.append({"type": name, "match": m.group(0)[:10] + "..."})
    return findings

def scan_directory(dir_path):
    results = {}
    for root, dirs, files in os.walk(dir_path):
        if ".git" in root or "__pycache__" in root:
            continue
        for file in files:
            full_path = os.path.join(root, file)
            try:
                with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                    found = scan_text(content)
                    if found:
                        results[full_path] = found
            except Exception:
                pass
    return results

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    res = scan_directory(target)
    print(json.dumps(res, indent=2))
