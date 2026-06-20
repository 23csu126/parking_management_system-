"""
auth.py
-------
Handles user registration and login. This is a "Controller" in our MVC
sense - it contains business logic and talks to the Database, but has
no knowledge of Tkinter/GUI widgets at all. The GUI layer (login_page.py)
calls into this class and only handles displaying results.

Security notes:
    - Passwords are hashed with bcrypt (salted, slow-by-design hash).
    - We NEVER store or log plain-text passwords.
    - Generic error messages are returned on login failure so an attacker
      cannot tell whether the username or the password was wrong.
"""

import bcrypt
from database import db
from models import row_to_user


class AuthManager:
    """Provides register() and login() used by the login/registration GUI."""

    def register(self, username: str, password: str, full_name: str, role: str = "operator"):
        """
        Creates a new user account.
        Returns (success: bool, message: str)
        """
        username = username.strip().lower()
        if not username or not password or not full_name:
            return False, "All fields are required."
        if len(password) < 6:
            return False, "Password must be at least 6 characters long."

        existing = db.fetch_one("SELECT user_id FROM users WHERE username = ?", (username,))
        if existing:
            return False, "Username already exists. Please choose another."

        password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        db.execute(
            "INSERT INTO users (username, password_hash, full_name, role) VALUES (?, ?, ?, ?)",
            (username, password_hash.decode("utf-8"), full_name.strip(), role),
        )
        return True, "Account created successfully. You can now log in."

    def login(self, username: str, password: str):
        """
        Verifies credentials.
        Returns (user: User|None, message: str)
        """
        username = username.strip().lower()
        row = db.fetch_one(
            "SELECT * FROM users WHERE username = ? AND is_active = 1", (username,)
        )
        if not row:
            return None, "Invalid username or password."

        stored_hash = row["password_hash"].encode("utf-8")
        if not bcrypt.checkpw(password.encode("utf-8"), stored_hash):
            return None, "Invalid username or password."

        return row_to_user(row), "Login successful."

    def ensure_default_admin(self):
        """
        Creates a default admin account (admin / admin123) on first run so
        the application is usable immediately after installation.
        This is called once from main.py at startup.
        """
        existing = db.fetch_one("SELECT user_id FROM users WHERE role = 'admin'")
        if not existing:
            self.register("admin", "admin123", "System Administrator", role="admin")


auth_manager = AuthManager()
