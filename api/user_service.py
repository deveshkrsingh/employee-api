"""
User service module for employee API.
Handles user lookup, creation, and management.
"""

import sqlite3
import hashlib


def get_db_connection():
    """Get database connection."""
    conn = sqlite3.connect("employees.db")
    conn.row_factory = sqlite3.Row
    return conn


# BUG 3: SQL injection — user input directly in query string
def get_user_by_name(username):
    """Get user by username."""
    conn = get_db_connection()
    cursor = conn.cursor()
    # VULNERABLE: string concatenation allows SQL injection
    # Should use parameterised query: WHERE username = ?
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()


# BUG 4: Password stored as plain MD5 — weak hashing
def create_user(username, password, role="employee"):
    """Create a new user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    # WEAK: MD5 is not suitable for password hashing
    # Should use bcrypt or argon2
    hashed = hashlib.md5(password.encode()).hexdigest()
    cursor.execute(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        (username, hashed, role)
    )
    conn.commit()
    return cursor.lastrowid


def get_user_by_id(user_id):
    """Get user by ID — correctly parameterised."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()


def update_user_role(user_id, new_role):
    """Update user role."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE users SET role = ? WHERE id = ?",
        (new_role, user_id)
    )
    conn.commit()
    return cursor.rowcount


def delete_user(user_id):
    """Delete user by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    return cursor.rowcount
