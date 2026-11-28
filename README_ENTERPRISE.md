# JWS-Lite Enterprise & Security Hardening Guide

Welcome to the enterprise documentation for **JWS-Lite**, a zero-dependency Python library and CLI for JSON Web Signatures (HS256/HS512).

## Features
- Zero external dependencies (Python standard library only: `hmac`, `hashlib`, `base64`, `json`).
- HS256 & HS512 cryptographic signing and verification.
- Robust CLI interface for header inspection, payload verification, and signature generation.
- Strict timing-attack resistant signature comparison (`hmac.compare_digest`).

## Installation
```bash
python3 -m pip install .
```

## Usage Example
```python
from jws_cli import sign, verify

secret = b"super-secret-key"
token = sign({"sub": "user_123"}, secret, algorithm="HS256")
payload = verify(token, secret)
print(payload)
```
