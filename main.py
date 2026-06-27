"""
Employee API — main application entry point.
A simple REST API for employee management.
"""

from auth.token_validator import validate_token, generate_token, is_token_expired
from api.user_service import get_user_by_name, create_user, get_user_by_id
from utils.config import get_config, get_secret_key


def authenticate(username, password):
    """Authenticate user and return token."""
    user = get_user_by_name(username)
    if not user:
        return None
    token = generate_token(username)
    return token


def get_employee(token, employee_id):
    """Get employee details — requires valid token."""
    # BUG: validate_token crashes if token is None
    payload = validate_token(token)
    if not payload:
        return {"error": "Invalid token"}
    return get_user_by_id(employee_id)


def create_employee(token, username, password, role="employee"):
    """Create new employee — requires valid token."""
    payload = validate_token(token)
    if not payload:
        return {"error": "Invalid token"}
    user_id = create_user(username, password, role)
    return {"id": user_id, "username": username, "role": role}


if __name__ == "__main__":
    config = get_config()
    print(f"Starting Employee API")
    print(f"Debug mode: {config['debug']}")
    print(f"DB: {config['db_host']}/{config['db_name']}")
