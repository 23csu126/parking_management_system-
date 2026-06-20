"""
dashboard.py
------------
The main hub shown after a successful login. Shows a quick occupancy
summary and provides navigation buttons to every other screen
(Vehicle Entry, Vehicle Exit, Parking Status, Reports).

Each navigation button opens the target screen as a tk.Toplevel
(a child window) rather than replacing the dashboard, so the operator
can keep the dashboard open and glance at it while working.
"""

import tkinter as tk
from tkinter import messagebox

from parking_manager import parking_manager
from config import APP_NAME, PRIMARY_COLOR, WINDOW_BG, FONT_FAMILY


class Dashboard(tk.Tk):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.title(f"{APP_NAME} - Dashboard")
        self.geometry("760x520")
        self.configure(bg=WINDOW_BG)

        self._build_topbar()
        self._build_summary_cards()
        self._build_menu_buttons()
        self.refresh_summary()

    # -----------------------------------------------------------
    def _build_topbar(self):
        bar = tk.Frame(self, bg=PRIMARY_COLOR, height=70)
        bar.pack(fill="x")
        tk.Label(
            bar, text=f"Welcome, {self.user.full_name} ({self.user.role.title()})",
            bg=PRIMARY_COLOR, fg="white", font=(FONT_FAMILY, 14, "bold"),
        ).pack(side="left", padx=20, pady=20)
        tk.Button(
            bar, text="Logout", command=self._logout, bg="white", fg=PRIMARY_COLOR,
            relief="flat", padx=10,
        ).pack(side="right", padx=20, pady=20)

    def _build_summary_cards(self):
        self.summary_frame = tk.Frame(self, bg=WINDOW_BG)
        self.summary_frame.pack(fill="x", padx=20, pady=15)

    def _build_menu_buttons(self):
        menu_frame = tk.Frame(self, bg=WINDOW_BG)
        menu_frame.pack(fill="both", expand=True, padx=20, pady=10)

        buttons = [
            ("🚙  Vehicle Entry", self.open_vehicle_entry, "#16a34a"),
            ("🏁  Vehicle Exit", self.open_vehicle_exit, "#dc2626"),
            ("📊  Parking Status", self.open_parking_status, "#2563eb"),
            ("📁  Reports", self.open_reports, "#7c3aed"),
        ]
        for i, (text, command, color) in enumerate(buttons):
            btn = tk.Button(
                menu_frame, text=text, command=command, bg=color, fg="white",
                font=(FONT_FAMILY, 13, "bold"), relief="flat", height=4,
            )
            btn.grid(row=i // 2, column=i % 2, padx=15, pady=15, sticky="nsew")

        menu_frame.grid_columnconfigure(0, weight=1)
        menu_frame.grid_columnconfigure(1, weight=1)
        menu_frame.grid_rowconfigure(0, weight=1)
        menu_frame.grid_rowconfigure(1, weight=1)

    # -----------------------------------------------------------
    def refresh_summary(self):
        for widget in self.summary_frame.winfo_children():
            widget.destroy()
        summary = parking_manager.get_occupancy_summary()
        for item in summary:
            card = tk.Frame(self.summary_frame, bg="white", padx=15, pady=10)
            card.pack(side="left", expand=True, fill="x", padx=5)
            tk.Label(card, text=item["vehicle_type"], font=(FONT_FAMILY, 10, "bold"), bg="white").pack()
            tk.Label(
                card, text=f"{item['occupied']} / {item['total']} occupied",
                font=(FONT_FAMILY, 12), bg="white", fg=PRIMARY_COLOR,
            ).pack()

    # -----------------------------------------------------------
    # Navigation - each screen refreshes the dashboard summary when closed
    # -----------------------------------------------------------
    def open_vehicle_entry(self):
        from vehicle_entry import VehicleEntryWindow
        VehicleEntryWindow(self, on_close=self.refresh_summary)

    def open_vehicle_exit(self):
        from vehicle_exit import VehicleExitWindow
        VehicleExitWindow(self, on_close=self.refresh_summary)

    def open_parking_status(self):
        from parking_status import ParkingStatusWindow
        ParkingStatusWindow(self)

    def open_reports(self):
        from reports_page import ReportsWindow
        ReportsWindow(self)

    def _logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.destroy()
            from login_page import LoginPage
            LoginPage().mainloop()


if __name__ == "__main__":
    # Allows running dashboard.py directly during development/testing
    # using a fake admin user (bypasses login).
    from models import User
    Dashboard(User(1, "admin", "Test Admin", "admin")).mainloop()
