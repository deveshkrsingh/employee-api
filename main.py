"""
Employee API — main application entry point.
A simple REST API for employee management.
"""

import hashlib

from auth.token_validator import validate_token, generate_token, is_token_expired, decode_token
from api.user_service import get_user_by_name, create_user, get_user_by_id
from utils.config import get_config, get_secret_key


def authenticate(username, password):
    """Authenticate user and return token."""
    user = get_user_by_name(username)
    if not user:
        return None
    # FIXED: verify submitted password against stored MD5 hash before issuing token
    stored_hash = user["password"]
    submitted_hash = hashlib.md5(password.encode()).hexdigest()
    if submitted_hash != stored_hash:
        return None
    token = generate_token(username)
    return token


def get_employee(token, employee_id):
    """Get employee details — requires valid token."""
    # validate_token now handles None safely after token_validator fix
    payload = validate_token(token)
    if not payload:
        return {"error": "Invalid token"}
    # FIXED: IDOR — enforce role-based access control before returning record
    requesting_user_id = decode_token(token)
    requesting_user = get_user_by_id(requesting_user_id) if requesting_user_id else None
    user_role = requesting_user["role"] if requesting_user else None
    if user_role not in ("admin", "manager") and str(requesting_user_id) != str(employee_id):
        return {"error": "Forbidden"}, 403
    employee = get_user_by_id(employee_id)
    if employee is None:
        return {"error": "Employee not found"}, 404
    return employee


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
