"""Verify timestamped webhook signatures using HMAC-SHA256."""
import hashlib
import hmac
import time

def sign(secret: bytes, timestamp: int, body: bytes) -> str:
    if not secret or not isinstance(body, bytes):
        raise ValueError("secret and byte body are required")
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret: bytes, timestamp: int, body: bytes, signature: str, now=None, tolerance=300) -> bool:
    if not secret or not isinstance(body, bytes) or not isinstance(signature, str):
        return False
    if tolerance < 0:
        return False
    current = int(time.time()) if now is None else int(now)
    if abs(current - int(timestamp)) > tolerance:
        return False
    expected = sign(secret, int(timestamp), body)
    supplied = signature.removeprefix("sha256=")
    return hmac.compare_digest(expected, supplied)
