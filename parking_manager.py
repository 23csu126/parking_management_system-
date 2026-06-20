"""
parking_manager.py
-------------------
The heart of the application. Handles:
    - Allocating a free slot for an incoming vehicle
    - Recording vehicle entry
    - Recording vehicle exit (delegates fee calc to payment_manager)
    - Searching vehicles (active or historical)
    - Reporting current slot occupancy

This is a "Controller" class - it sits between the GUI (views) and the
Database (model), containing all the actual parking-domain rules.
"""

from database import db
from models import row_to_entry, row_to_slot
from utils import clean_vehicle_number, now_str


class ParkingManager:

    # -------------------------------------------------------------
    # Slot management
    # -------------------------------------------------------------
    def get_all_slots(self, vehicle_type: str = None):
        """Returns all slots, optionally filtered by vehicle type."""
        if vehicle_type:
            rows = db.fetch_all(
                "SELECT * FROM parking_slots WHERE vehicle_type = ? ORDER BY slot_number",
                (vehicle_type,),
            )
        else:
            rows = db.fetch_all("SELECT * FROM parking_slots ORDER BY vehicle_type, slot_number")
        return [row_to_slot(r) for r in rows]

    def get_occupancy_summary(self):
        """Returns counts of free/occupied slots per vehicle type, for the dashboard."""
        rows = db.fetch_all(
            """
            SELECT vehicle_type,
                   SUM(CASE WHEN status='FREE' THEN 1 ELSE 0 END) AS free,
                   SUM(CASE WHEN status='OCCUPIED' THEN 1 ELSE 0 END) AS occupied,
                   COUNT(*) AS total
            FROM parking_slots
            GROUP BY vehicle_type
            """
        )
        return [dict(r) for r in rows]

    def _find_free_slot(self, vehicle_type: str):
        return db.fetch_one(
            "SELECT * FROM parking_slots WHERE vehicle_type = ? AND status = 'FREE' "
            "ORDER BY slot_number LIMIT 1",
            (vehicle_type,),
        )

    # -------------------------------------------------------------
    # Vehicle entry
    # -------------------------------------------------------------
    def vehicle_entry(self, vehicle_number: str, vehicle_type: str,
                       owner_name: str = "", phone_number: str = "", created_by: int = None):
        """
        Registers a new vehicle entry: finds a free slot, marks it occupied,
        and creates a vehicle_entries row.
        Returns (success: bool, message: str, entry_id: int|None)
        """
        vehicle_number = clean_vehicle_number(vehicle_number)

        already_parked = db.fetch_one(
            "SELECT entry_id FROM vehicle_entries WHERE vehicle_number = ? AND status = 'PARKED'",
            (vehicle_number,),
        )
        if already_parked:
            return False, f"Vehicle {vehicle_number} is already parked inside.", None

        slot = self._find_free_slot(vehicle_type)
        if not slot:
            return False, f"No free {vehicle_type} slots available right now.", None

        cursor = db.execute(
            """INSERT INTO vehicle_entries
               (vehicle_number, vehicle_type, owner_name, phone_number, slot_id,
                entry_time, status, created_by)
               VALUES (?, ?, ?, ?, ?, ?, 'PARKED', ?)""",
            (vehicle_number, vehicle_type, owner_name.strip(), phone_number.strip(),
             slot["slot_id"], now_str(), created_by),
        )
        db.execute("UPDATE parking_slots SET status = 'OCCUPIED' WHERE slot_id = ?", (slot["slot_id"],))

        return True, f"Vehicle {vehicle_number} parked at slot {slot['slot_number']}.", cursor.lastrowid

    # -------------------------------------------------------------
    # Vehicle exit
    # -------------------------------------------------------------
    def get_active_entry_by_number(self, vehicle_number: str):
        """Finds a currently parked vehicle by its number (for the exit screen)."""
        vehicle_number = clean_vehicle_number(vehicle_number)
        row = db.fetch_one(
            """SELECT ve.*, ps.slot_number FROM vehicle_entries ve
               JOIN parking_slots ps ON ve.slot_id = ps.slot_id
               WHERE ve.vehicle_number = ? AND ve.status = 'PARKED'""",
            (vehicle_number,),
        )
        return row_to_entry(row) if row else None

    def process_exit(self, entry_id: int, fee_amount: float):
        """
        Marks an entry as EXITED, frees its slot, and records the fee.
        The actual fee CALCULATION lives in payment_manager.py - this method
        just persists the final number that was agreed/calculated.
        """
        entry = db.fetch_one("SELECT * FROM vehicle_entries WHERE entry_id = ?", (entry_id,))
        if not entry:
            return False, "Entry not found."
        if entry["status"] == "EXITED":
            return False, "This vehicle has already exited."

        db.execute(
            """UPDATE vehicle_entries
               SET exit_time = ?, fee_amount = ?, status = 'EXITED', payment_status = 'PAID'
               WHERE entry_id = ?""",
            (now_str(), fee_amount, entry_id),
        )
        db.execute("UPDATE parking_slots SET status = 'FREE' WHERE slot_id = ?", (entry["slot_id"],))
        return True, "Vehicle exit recorded successfully."

    # -------------------------------------------------------------
    # Search & history
    # -------------------------------------------------------------
    def search_vehicle(self, keyword: str):
        """Searches both active and historical entries by partial vehicle number."""
        keyword = f"%{clean_vehicle_number(keyword)}%"
        rows = db.fetch_all(
            """SELECT ve.*, ps.slot_number FROM vehicle_entries ve
               JOIN parking_slots ps ON ve.slot_id = ps.slot_id
               WHERE ve.vehicle_number LIKE ?
               ORDER BY ve.entry_time DESC""",
            (keyword,),
        )
        return [row_to_entry(r) for r in rows]

    def get_all_parked_vehicles(self):
        rows = db.fetch_all(
            """SELECT ve.*, ps.slot_number FROM vehicle_entries ve
               JOIN parking_slots ps ON ve.slot_id = ps.slot_id
               WHERE ve.status = 'PARKED'
               ORDER BY ve.entry_time DESC"""
        )
        return [row_to_entry(r) for r in rows]

    def get_history(self, limit: int = 200):
        rows = db.fetch_all(
            """SELECT ve.*, ps.slot_number FROM vehicle_entries ve
               JOIN parking_slots ps ON ve.slot_id = ps.slot_id
               ORDER BY ve.entry_time DESC LIMIT ?""",
            (limit,),
        )
        return [row_to_entry(r) for r in rows]


parking_manager = ParkingManager()
