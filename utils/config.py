"""
Configuration module for employee API.
Loads application settings and secrets.
"""

import os
import secrets

SECRET_KEY = os.environ.get("SECRET_KEY", secrets.token_hex(32))

DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_USER = os.environ.get("DB_USER", "admin")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
DB_NAME = os.environ.get("DB_NAME", "employees")

DEBUG = os.environ.get("DEBUG", "false").lower() == "true"

CONNECTION_TIMEOUT = 30


def get_config():
    """Return application configuration."""
    return {
        "secret_key": SECRET_KEY,
        "db_host": DB_HOST,
        "db_user": DB_USER,
        "db_password": DB_PASSWORD,
        "db_name": DB_NAME,
        "debug": DEBUG,
        "timeout": CONNECTION_TIMEOUT
    }


def get_secret_key():
    """Return the secret key for token signing — re-reads env var each call."""
    return os.environ.get("SECRET_KEY", SECRET_KEY)


def is_debug_mode():
    """Check if app is running in debug mode."""
    return DEBUG
