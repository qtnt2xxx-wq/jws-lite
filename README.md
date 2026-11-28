# JWS CLI & Library

A lightweight, zero-dependency Python library and CLI tool for JSON Web Signatures (JWS) using HMAC-SHA256 (HS256).

## Features
- Pure Python implementation (zero external dependencies).
- Strict validation of compact serialization format.
- Secure timing-attack resistant signature comparison (`hmac.compare_digest`).
- Full unit test coverage.

## Installation
```bash
pip install .
```

## Usage
```python
from jws_cli import JWS

secret = "my-super-secret-key"
payload = {"user_id": 42, "role": "admin"}

# Sign
token = JWS.sign(payload, secret)
print("Token:", token)

# Verify
verified = JWS.verify(token, secret)
print("Verified Payload:", verified)
```
