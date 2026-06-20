"""
parking_status.py
-------------------
Read-only dashboard screen showing:
    1. A color-coded grid of every slot (green = free, red = occupied)
    2. A table listing every vehicle currently parked

Uses ttk.Treeview for the table, which is the standard Tkinter widget
for tabular data.
"""

import tkinter as tk
from tkinter import ttk

from parking_manager import parking_manager
from utils import format_datetime
from config import FONT_FAMILY


class ParkingStatusWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Parking Status")
        self.geometry("700x550")

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        grid_tab = tk.Frame(notebook)
        table_tab = tk.Frame(notebook)
        notebook.add(grid_tab, text="Slot Grid")
        notebook.add(table_tab, text="Parked Vehicles")

        self._build_slot_grid(grid_tab)
        self._build_vehicle_table(table_tab)

    # -----------------------------------------------------------
    def _build_slot_grid(self, parent):
        canvas_frame = tk.Frame(parent)
        canvas_frame.pack(fill="both", expand=True, padx=10, pady=10)

        slots = parking_manager.get_all_slots()
        col_count = 8
        for index, slot in enumerate(slots):
            color = "#16a34a" if slot.is_free else "#dc2626"
            cell = tk.Label(
                canvas_frame, text=slot.slot_number, bg=color, fg="white",
                width=10, height=2, font=(FONT_FAMILY, 9, "bold"), relief="raised",
            )
            cell.grid(row=index // col_count, column=index % col_count, padx=4, pady=4)

        legend = tk.Frame(parent)
        legend.pack(pady=10)
        tk.Label(legend, text="🟩 Free", padx=10).pack(side="left")
        tk.Label(legend, text="🟥 Occupied", padx=10).pack(side="left")

    # -----------------------------------------------------------
    def _build_vehicle_table(self, parent):
        columns = ("vehicle_number", "vehicle_type", "slot_number", "entry_time", "duration")
        tree = ttk.Treeview(parent, columns=columns, show="headings")
        headings = {
            "vehicle_number": "Vehicle No.", "vehicle_type": "Type",
            "slot_number": "Slot", "entry_time": "Entry Time", "duration": "Duration",
        }
        for col in columns:
            tree.heading(col, text=headings[col])
            tree.column(col, width=120, anchor="center")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        for entry in parking_manager.get_all_parked_vehicles():
            tree.insert("", "end", values=(
                entry.vehicle_number, entry.vehicle_type, entry.slot_number,
                format_datetime(entry.entry_time), entry.duration_str,
            ))
