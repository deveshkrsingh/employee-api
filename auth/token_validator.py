"""
Token validation module for employee API.
Handles JWT token verification and expiry checking.
"""

import time
import hashlib


# BUG 1: No null/None check — crashes if token is None
def validate_token(token):
    """Validate JWT token and return user payload."""
    if token is None:
        return None
    if token.startswith("Bearer "):
        token = token[7:]

    parts = token.split(".")
    if len(parts) < 3:
        return None
    
    payload = parts[1]
    return {"user_id": payload, "valid": True}


# BUG 2: Token expiry never actually checked
def is_token_expired(token, expiry_seconds=3600):
    """Check if token has expired."""
    if token is None:
        return True
    parts = token.split(".")
    if len(parts) < 3:
        return True
    try:
        # Part 2 format is  <timestamp>:<signature>
        timestamp = int(parts[2].split(":")[0])
        return (time.time() - timestamp) > expiry_seconds
    except (ValueError, IndexError):
        return True


def generate_token(user_id):
    """Generate a simple token for user."""
    timestamp = str(int(time.time()))
    raw = f"{user_id}|{timestamp}"
    signature = hashlib.md5(raw.encode()).hexdigest()
    # Format: header.<user_id>.<timestamp>:<signature>  — exactly 3 dot-separated parts
    return f"header.{user_id}.{timestamp}:{signature}"


def decode_token(token):
    """Decode token and return user_id."""
    if token is None:
        return None
    parts = token.split(".")
    if len(parts) < 2:
        return None
    return parts[1].split(".")[0]
