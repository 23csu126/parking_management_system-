"""
main.py
-------
Single entry point for the application.
Run with:  python main.py

Startup sequence:
    1. Importing `database` triggers schema creation + slot seeding.
    2. auth_manager.ensure_default_admin() creates the admin/admin123
       account if no admin exists yet (first-run convenience).
    3. The LoginPage window is launched.
"""

from database import db  # noqa: F401  (import triggers schema init)
from auth import auth_manager
from login_page import LoginPage


def main():
    auth_manager.ensure_default_admin()
    app = LoginPage()
    app.mainloop()


if __name__ == "__main__":
    main()
