"""
login_page.py
--------------
The very first screen the user sees. Provides Login and Register tabs.
On successful login, it destroys itself and launches dashboard.py,
passing along the logged-in User object so the dashboard can show
"Welcome, <name>" and enforce role-based permissions.

This file is purely "View" - it draws widgets and reacts to clicks.
All real logic (checking passwords, etc.) is delegated to auth.py.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from auth import auth_manager
from config import APP_NAME, PRIMARY_COLOR, WINDOW_BG, FONT_FAMILY


class LoginPage(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} - Login")
        self.geometry("420x480")
        self.resizable(False, False)
        self.configure(bg=WINDOW_BG)

        self._build_header()
        self._build_notebook()
        self.bind("<Return>", lambda e: self._on_login())

    # -----------------------------------------------------------
    def _build_header(self):
        tk.Label(
            self, text="🚗 " + APP_NAME, font=(FONT_FAMILY, 16, "bold"),
            bg=WINDOW_BG, fg="white", pady=20,
        ).pack(fill="x")

    def _build_notebook(self):
        style = ttk.Style(self)
        style.theme_use("default")
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=20, pady=10)

        login_tab = tk.Frame(notebook, bg="white")
        register_tab = tk.Frame(notebook, bg="white")
        notebook.add(login_tab, text="Login")
        notebook.add(register_tab, text="Register")

        self._build_login_tab(login_tab)
        self._build_register_tab(register_tab)

    # -----------------------------------------------------------
    def _build_login_tab(self, parent):
        tk.Label(parent, text="Username", bg="white", anchor="w").pack(fill="x", padx=30, pady=(30, 0))
        self.login_username = tk.Entry(parent, font=(FONT_FAMILY, 11))
        self.login_username.pack(fill="x", padx=30, pady=5)

        tk.Label(parent, text="Password", bg="white", anchor="w").pack(fill="x", padx=30, pady=(10, 0))
        self.login_password = tk.Entry(parent, font=(FONT_FAMILY, 11), show="*")
        self.login_password.pack(fill="x", padx=30, pady=5)

        tk.Button(
            parent, text="Login", bg=PRIMARY_COLOR, fg="white", font=(FONT_FAMILY, 11, "bold"),
            relief="flat", pady=8, command=self._on_login,
        ).pack(fill="x", padx=30, pady=20)

        tk.Label(
            parent, text="Default admin login: admin / admin123",
            bg="white", fg="#64748b", font=(FONT_FAMILY, 8),
        ).pack()

    def _build_register_tab(self, parent):
        fields = [("Full Name", "reg_fullname"), ("Username", "reg_username"), ("Password", "reg_password")]
        for label_text, attr_name in fields:
            tk.Label(parent, text=label_text, bg="white", anchor="w").pack(fill="x", padx=30, pady=(15, 0))
            show = "*" if "password" in attr_name else ""
            entry = tk.Entry(parent, font=(FONT_FAMILY, 11), show=show)
            entry.pack(fill="x", padx=30, pady=5)
            setattr(self, attr_name, entry)

        tk.Button(
            parent, text="Create Account", bg="#16a34a", fg="white", font=(FONT_FAMILY, 11, "bold"),
            relief="flat", pady=8, command=self._on_register,
        ).pack(fill="x", padx=30, pady=20)

    # -----------------------------------------------------------
    # Event handlers - delegate to AuthManager, never touch SQL directly
    # -----------------------------------------------------------
    def _on_login(self):
        username = self.login_username.get()
        password = self.login_password.get()
        user, message = auth_manager.login(username, password)
        if user is None:
            messagebox.showerror("Login Failed", message)
            return
        self.destroy()
        from dashboard import Dashboard  # local import avoids circular import at module load
        Dashboard(user).mainloop()

    def _on_register(self):
        full_name = self.reg_fullname.get()
        username = self.reg_username.get()
        password = self.reg_password.get()
        success, message = auth_manager.register(username, password, full_name)
        if success:
            messagebox.showinfo("Registration", message)
        else:
            messagebox.showerror("Registration Failed", message)


if __name__ == "__main__":
    LoginPage().mainloop()
