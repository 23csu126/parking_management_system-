"""
vehicle_exit.py
-----------------
Toplevel window for processing a vehicle's exit:
    1. Operator types/searches the vehicle number.
    2. System shows entry details + auto-calculated fee (payment_manager).
    3. Operator picks a payment method and confirms.
    4. parking_manager.process_exit() + payment_manager.record_payment()
       are called, and a text receipt is displayed.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from parking_manager import parking_manager
from payment_manager import payment_manager
from utils import format_currency, format_datetime
from config import PRIMARY_COLOR, FONT_FAMILY


class VehicleExitWindow(tk.Toplevel):
    def __init__(self, parent, on_close=None):
        super().__init__(parent)
        self.on_close = on_close
        self.current_entry = None
        self.calculated_fee = None

        self.title("Vehicle Exit")
        self.geometry("420x480")
        self.resizable(False, False)
        self.grab_set()

        self._build_search_bar()
        self._build_details_panel()
        self.protocol("WM_DELETE_WINDOW", self._close)

    # -----------------------------------------------------------
    def _build_search_bar(self):
        tk.Label(self, text="🏁 Vehicle Exit", font=(FONT_FAMILY, 14, "bold")).pack(pady=15)

        search_frame = tk.Frame(self)
        search_frame.pack(fill="x", padx=20)
        self.search_entry = tk.Entry(search_frame, font=(FONT_FAMILY, 11))
        self.search_entry.pack(side="left", fill="x", expand=True)
        self.search_entry.bind("<Return>", lambda e: self._search())
        tk.Button(search_frame, text="Find", command=self._search, bg=PRIMARY_COLOR, fg="white").pack(
            side="left", padx=(8, 0)
        )

    def _build_details_panel(self):
        self.details_frame = tk.Frame(self)
        self.details_frame.pack(fill="both", expand=True, padx=20, pady=15)
        self.placeholder_label = tk.Label(
            self.details_frame, text="Search for a parked vehicle by its number.",
            fg="#64748b",
        )
        self.placeholder_label.pack(pady=40)

    # -----------------------------------------------------------
    def _search(self):
        number = self.search_entry.get().strip()
        if not number:
            return
        entry = parking_manager.get_active_entry_by_number(number)
        for widget in self.details_frame.winfo_children():
            widget.destroy()

        if not entry:
            tk.Label(
                self.details_frame, text=f"No parked vehicle found for '{number}'.", fg="#dc2626"
            ).pack(pady=40)
            self.current_entry = None
            return

        self.current_entry = entry
        fee_info = payment_manager.calculate_fee(entry.vehicle_type, entry.entry_time)
        self.calculated_fee = fee_info["amount"]

        rows = [
            ("Vehicle Number", entry.vehicle_number),
            ("Vehicle Type", entry.vehicle_type),
            ("Slot", entry.slot_number),
            ("Owner", entry.owner_name or "-"),
            ("Entry Time", format_datetime(entry.entry_time)),
            ("Duration (billed)", f"{fee_info['total_hours_billed']} hour(s)"),
            ("Fee Amount", format_currency(self.calculated_fee)),
        ]
        for label, value in rows:
            row_frame = tk.Frame(self.details_frame)
            row_frame.pack(fill="x", pady=4)
            tk.Label(row_frame, text=label + ":", width=16, anchor="w", font=(FONT_FAMILY, 9, "bold")).pack(side="left")
            tk.Label(row_frame, text=str(value), anchor="w").pack(side="left")

        method_frame = tk.Frame(self.details_frame)
        method_frame.pack(fill="x", pady=(15, 5))
        tk.Label(method_frame, text="Payment Method:", font=(FONT_FAMILY, 9, "bold")).pack(side="left")
        self.payment_method = ttk.Combobox(
            method_frame, values=["Cash", "Card", "UPI"], width=12, state="readonly"
        )
        self.payment_method.current(0)
        self.payment_method.pack(side="left", padx=10)

        tk.Button(
            self.details_frame, text="Confirm Exit & Collect Payment", bg="#16a34a", fg="white",
            font=(FONT_FAMILY, 11, "bold"), relief="flat", pady=10,
            command=self._confirm_exit,
        ).pack(fill="x", pady=20)

    def _confirm_exit(self):
        if not self.current_entry:
            return
        entry = self.current_entry
        success, message = parking_manager.process_exit(entry.entry_id, self.calculated_fee)
        if not success:
            messagebox.showerror("Exit Failed", message)
            return

        method = self.payment_method.get()
        receipt_number = payment_manager.record_payment(entry.entry_id, self.calculated_fee, method)

        # Re-fetch the entry so exit_time/fee reflect what was just saved
        updated_entry = parking_manager.search_vehicle(entry.vehicle_number)[0]
        receipt_text = payment_manager.get_receipt_text(updated_entry, receipt_number, method)
        self._show_receipt(receipt_text)

    def _show_receipt(self, receipt_text: str):
        receipt_win = tk.Toplevel(self)
        receipt_win.title("Payment Receipt")
        receipt_win.geometry("340x420")
        text_widget = tk.Text(receipt_win, font=("Courier New", 10), wrap="word")
        text_widget.insert("1.0", receipt_text)
        text_widget.config(state="disabled")
        text_widget.pack(fill="both", expand=True, padx=10, pady=10)
        tk.Button(receipt_win, text="Close", command=lambda: [receipt_win.destroy(), self._close()]).pack(pady=5)

    def _close(self):
        if self.on_close:
            self.on_close()
        self.destroy()
