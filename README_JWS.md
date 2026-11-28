# JWS CLI & Library

A lightweight, zero-dependency Python implementation of JSON Web Signatures (JWS) supporting HMAC SHA-256, SHA-384, and SHA-512.

## Features
- Zero external dependencies (uses standard library `hmac`, `hashlib`, `base64`, `json`).
- Supports `HS256`, `HS384`, `HS512`.
- Robust signature generation and verification.
- Comprehensive unit test coverage.

## Installation & Usage

```python
from jws_cli import sign, verify

secret = "my-super-secret-key"
payload = {"sub": "user_123", "role": "admin"}

# Sign
token = sign(payload, secret, alg="HS256")
print("Token:", token)

# Verify
verified_payload = verify(token, secret)
print("Payload:", verified_payload)
```
