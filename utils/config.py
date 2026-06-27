"""
Configuration module for employee API.
Loads application settings and secrets.
"""

import os


# BUG 5: Hardcoded secret key in source code
# Should read from environment variable
SECRET_KEY = os.environ.get("SECRET_KEY", "super_secret_key_12345")

# BUG 6: Hardcoded database credentials
DB_HOST = "localhost"
DB_USER = "admin"
DB_PASSWORD = "admin123"
DB_NAME = "employees"

# BUG 7: Debug mode hardcoded to True
# Should be False in production
DEBUG = os.environ.get("DEBUG", "false").lower() == "true"

# BUG 8: No timeout configured — connections never close
CONNECTION_TIMEOUT = None

# Correct pattern for reference (commented out)
# SECRET_KEY = os.environ.get("SECRET_KEY")
# DB_PASSWORD = os.environ.get("DB_PASSWORD")


def get_config():
    """Return application configuration."""
    return {
        "secret_key": SECRET_KEY,
        "db_host": DB_HOST,
        "db_user": DB_USER,
        "db_password": DB_PASSWORD,
        "db_name": DB_NAME,
        "debug": os.environ.get("DEBUG", "false").lower() == "true",
        "timeout": CONNECTION_TIMEOUT
    }


def get_secret_key():
    """Return the secret key for token signing."""
    return os.environ.get("SECRET_KEY", SECRET_KEY)


def is_debug_mode():
    """Check if app is running in debug mode."""
    return DEBUG
