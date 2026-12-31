"""Verify timestamped webhook signatures using HMAC-SHA256."""
import hashlib
import hmac
import time

def sign(secret: bytes, timestamp: int, body: bytes) -> str:
    if not isinstance(secret, bytes) or not secret or not isinstance(body, bytes):
        raise ValueError("secret and byte body are required")
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        raise ValueError("timestamp must be an integer")
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret: bytes, timestamp: int, body: bytes, signature: str, now=None, tolerance=300) -> bool:
    if not isinstance(secret, bytes) or not secret or not isinstance(body, bytes) or not isinstance(signature, str):
        return False
    if isinstance(timestamp, bool) or not isinstance(timestamp, int) or tolerance < 0:
        return False
    try:
        current = int(time.time()) if now is None else int(now)
    except (TypeError, ValueError, OverflowError):
        return False
    if abs(current - timestamp) > tolerance:
        return False
    expected = sign(secret, timestamp, body)
    supplied = signature.removeprefix("sha256=")
    return hmac.compare_digest(expected, supplied)
