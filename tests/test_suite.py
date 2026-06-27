"""
Test suite for Employee API.
Current status: 6/10 passing, 4 failing.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from auth.token_validator import validate_token, generate_token, is_token_expired, decode_token
from utils.config import get_config, get_secret_key


# ── PASSING TESTS ──────────────────────────────────────

def test_generate_token_returns_string():
    """Token generation returns a string."""
    token = generate_token("user123")
    assert isinstance(token, str)


def test_generate_token_has_three_parts():
    """Token has three dot-separated parts."""
    token = generate_token("user123")
    parts = token.split(".")
    assert len(parts) == 3


def test_decode_token_returns_user_id():
    """Decode token returns correct user ID."""
    token = generate_token("devesh")
    user_id = decode_token(token)
    assert user_id == "devesh"


def test_decode_token_with_none_returns_none():
    """Decode with None input returns None safely."""
    result = decode_token(None)
    assert result is None


def test_get_config_returns_dict():
    """Config returns a dictionary."""
    config = get_config()
    assert isinstance(config, dict)


def test_get_config_has_required_keys():
    """Config has all required keys."""
    config = get_config()
    required = ["secret_key", "db_host", "db_name", "debug"]
    for key in required:
        assert key in config


# ── FAILING TESTS ──────────────────────────────────────

def test_validate_token_with_none_raises_no_error():
    """
    FAILING: validate_token(None) should return None gracefully.
    Currently crashes with AttributeError because no null check.
    """
    result = validate_token(None)
    assert result is None


def test_token_expiry_is_checked():
    """
    FAILING: is_token_expired should return True for old tokens.
    Currently always returns False — expiry logic missing.
    """
    old_token = "header.user.oldsignature"
    result = is_token_expired(old_token, expiry_seconds=0)
    assert result is True


def test_secret_key_not_hardcoded():
    """
    FAILING: Secret key should come from environment variable.
    Currently hardcoded as 'super_secret_key_12345'.
    """
    import os
    os.environ["SECRET_KEY"] = "env_secret_key"
    key = get_secret_key()
    assert key == "env_secret_key"


def test_debug_mode_off_by_default():
    """
    FAILING: Debug mode should be False unless explicitly enabled.
    Currently hardcoded to True — dangerous in production.
    """
    config = get_config()
    assert config["debug"] is False
