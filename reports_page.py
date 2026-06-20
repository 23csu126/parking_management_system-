"""
reports_page.py
-----------------
Reports & analytics screen: shows total revenue, revenue split by vehicle
type, and lets the operator export the full history to CSV (via
report_manager.export_history_csv).
"""

import tkinter as tk
from tkinter import ttk, messagebox

from report_manager import report_manager
from parking_manager import parking_manager
from utils import format_currency, format_datetime
from config import PRIMARY_COLOR, FONT_FAMILY


class ReportsWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Reports")
        self.geometry("750x550")

        self._build_summary()
        self._build_history_table()
        self._build_export_button()

    # -----------------------------------------------------------
    def _build_summary(self):
        summary = report_manager.get_revenue_summary()
        by_type = report_manager.get_revenue_by_vehicle_type()

        top = tk.Frame(self)
        top.pack(fill="x", padx=15, pady=15)

        tk.Label(
            top, text=f"Total Revenue: {format_currency(summary['total_revenue'])}",
            font=(FONT_FAMILY, 13, "bold"), fg=PRIMARY_COLOR,
        ).pack(anchor="w")
        tk.Label(
            top, text=f"Total Vehicles Served: {summary['total_vehicles']}",
            font=(FONT_FAMILY, 10),
        ).pack(anchor="w")

        breakdown = tk.Frame(self)
        breakdown.pack(fill="x", padx=15, pady=(0, 10))
        for item in by_type:
            tk.Label(
                breakdown,
                text=f"{item['vehicle_type']}: {item['count']} vehicles, "
                     f"{format_currency(item['revenue'])}",
                font=(FONT_FAMILY, 9),
            ).pack(anchor="w")

    # -----------------------------------------------------------
    def _build_history_table(self):
        tk.Label(self, text="Recent History", font=(FONT_FAMILY, 11, "bold")).pack(anchor="w", padx=15)

        columns = ("vehicle_number", "type", "slot", "entry", "exit", "fee", "status")
        tree = ttk.Treeview(self, columns=columns, show="headings", height=14)
        headings = {
            "vehicle_number": "Vehicle No.", "type": "Type", "slot": "Slot",
            "entry": "Entry Time", "exit": "Exit Time", "fee": "Fee", "status": "Status",
        }
        widths = {"vehicle_number": 90, "type": 80, "slot": 60, "entry": 130, "exit": 130, "fee": 70, "status": 70}
        for col in columns:
            tree.heading(col, text=headings[col])
            tree.column(col, width=widths[col], anchor="center")
        tree.pack(fill="both", expand=True, padx=15, pady=10)

        for entry in parking_manager.get_history(limit=200):
            tree.insert("", "end", values=(
                entry.vehicle_number, entry.vehicle_type, entry.slot_number,
                format_datetime(entry.entry_time),
                format_datetime(entry.exit_time) if entry.exit_time else "-",
                format_currency(entry.fee_amount) if entry.fee_amount else "-",
                entry.status,
            ))

    def _build_export_button(self):
        tk.Button(
            self, text="Export Full History to CSV", bg=PRIMARY_COLOR, fg="white",
            font=(FONT_FAMILY, 10, "bold"), relief="flat", pady=8,
            command=self._export,
        ).pack(fill="x", padx=15, pady=(0, 15))

    def _export(self):
        path = report_manager.export_history_csv()
        messagebox.showinfo("Export Complete", f"History exported to:\n{path}")
