"""
vehicle_entry.py
-----------------
Toplevel window form for registering a new vehicle entry.
Validates input via utils.py, then delegates the actual slot allocation
and database insert to parking_manager.vehicle_entry().
"""

import tkinter as tk
from tkinter import ttk, messagebox

from parking_manager import parking_manager
from utils import validate_vehicle_number, validate_phone
from config import VEHICLE_TYPES, PRIMARY_COLOR, FONT_FAMILY


class VehicleEntryWindow(tk.Toplevel):
    def __init__(self, parent, on_close=None):
        super().__init__(parent)
        self.on_close = on_close
        self.user = getattr(parent, "user", None)
        self.title("Vehicle Entry")
        self.geometry("400x420")
        self.resizable(False, False)
        self.grab_set()  # makes this window modal relative to the dashboard

        self._build_form()
        self.protocol("WM_DELETE_WINDOW", self._close)

    def _build_form(self):
        tk.Label(self, text="🚙 New Vehicle Entry", font=(FONT_FAMILY, 14, "bold")).pack(pady=15)

        form = tk.Frame(self)
        form.pack(fill="both", expand=True, padx=20)

        tk.Label(form, text="Vehicle Number*").grid(row=0, column=0, sticky="w", pady=8)
        self.vehicle_number = tk.Entry(form, width=25)
        self.vehicle_number.grid(row=0, column=1, pady=8)

        tk.Label(form, text="Vehicle Type*").grid(row=1, column=0, sticky="w", pady=8)
        self.vehicle_type = ttk.Combobox(form, values=VEHICLE_TYPES, width=22, state="readonly")
        self.vehicle_type.current(0)
        self.vehicle_type.grid(row=1, column=1, pady=8)

        tk.Label(form, text="Owner Name").grid(row=2, column=0, sticky="w", pady=8)
        self.owner_name = tk.Entry(form, width=25)
        self.owner_name.grid(row=2, column=1, pady=8)

        tk.Label(form, text="Phone Number").grid(row=3, column=0, sticky="w", pady=8)
        self.phone_number = tk.Entry(form, width=25)
        self.phone_number.grid(row=3, column=1, pady=8)

        tk.Label(form, text="* Required fields", fg="#64748b", font=(FONT_FAMILY, 8)).grid(
            row=4, column=0, columnspan=2, sticky="w", pady=(5, 0)
        )

        tk.Button(
            self, text="Confirm Entry & Allocate Slot", bg=PRIMARY_COLOR, fg="white",
            font=(FONT_FAMILY, 11, "bold"), relief="flat", pady=10,
            command=self._submit,
        ).pack(fill="x", padx=20, pady=25)

    def _submit(self):
        vehicle_number = self.vehicle_number.get().strip()
        vehicle_type = self.vehicle_type.get()
        owner_name = self.owner_name.get().strip()
        phone_number = self.phone_number.get().strip()

        # ---- Input validation (never trust raw GUI input) ----
        if not validate_vehicle_number(vehicle_number):
            messagebox.showerror("Invalid Input", "Enter a valid vehicle number, e.g. MH12AB1234.")
            return
        if not validate_phone(phone_number):
            messagebox.showerror("Invalid Input", "Enter a valid 10-digit phone number, or leave it blank.")
            return

        created_by = self.user.user_id if self.user else None
        success, message, entry_id = parking_manager.vehicle_entry(
            vehicle_number, vehicle_type, owner_name, phone_number, created_by
        )
        if success:
            messagebox.showinfo("Success", message)
            self._close()
        else:
            messagebox.showerror("Entry Failed", message)

    def _close(self):
        if self.on_close:
            self.on_close()
        self.destroy()
