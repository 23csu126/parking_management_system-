"""
payment_manager.py
-------------------
Handles fee calculation and payment/receipt recording. Kept separate from
parking_manager.py because "money logic" changes for different reasons than
"slot logic" does (Single Responsibility Principle).
"""

import math
from datetime import datetime
from database import db
from config import FEE_STRUCTURE, MINIMUM_FEE
from utils import generate_receipt_number, now_str


class PaymentManager:

    def calculate_fee(self, vehicle_type: str, entry_time_str: str, exit_time: datetime = None) -> dict:
        """
        Calculates the parking fee based on duration.
        Rule: first hour (or part of) = first_hour rate.
              every additional hour (or part of) = additional_hour rate.
        Returns a dict with duration info and the final amount, so the GUI
        can display a clear breakdown to the user before confirming.
        """
        entry_time = datetime.strptime(entry_time_str, "%Y-%m-%d %H:%M:%S")
        exit_time = exit_time or datetime.now()
        duration = exit_time - entry_time
        total_minutes = max(duration.total_seconds() / 60, 1)  # avoid zero/negative
        total_hours = math.ceil(total_minutes / 60)  # round UP - partial hour counts as full hour

        rates = FEE_STRUCTURE.get(vehicle_type, FEE_STRUCTURE["4-Wheeler"])
        if total_hours <= 1:
            amount = rates["first_hour"]
        else:
            amount = rates["first_hour"] + (total_hours - 1) * rates["additional_hour"]

        amount = max(amount, MINIMUM_FEE)

        return {
            "entry_time": entry_time,
            "exit_time": exit_time,
            "total_minutes": round(total_minutes),
            "total_hours_billed": total_hours,
            "amount": amount,
        }

    def record_payment(self, entry_id: int, amount: float, payment_method: str = "Cash") -> str:
        """Inserts a payment row and returns the generated receipt number."""
        receipt_number = generate_receipt_number()
        db.execute(
            """INSERT INTO payments (entry_id, receipt_number, amount, payment_method, payment_time)
               VALUES (?, ?, ?, ?, ?)""",
            (entry_id, receipt_number, amount, payment_method, now_str()),
        )
        return receipt_number

    def get_receipt_text(self, entry, receipt_number: str, payment_method: str) -> str:
        """
        Builds a plain-text receipt that can be shown in a popup, printed,
        or saved to a .txt file. Kept as a simple string (no external
        printing library needed) to keep the project dependency-light.
        """
        from utils import format_currency, format_datetime
        from config import APP_NAME, ORGANIZATION

        lines = [
            "=" * 40,
            APP_NAME.center(40),
            ORGANIZATION.center(40),
            "=" * 40,
            f"Receipt No : {receipt_number}",
            f"Date       : {format_datetime(entry.exit_time)}",
            "-" * 40,
            f"Vehicle No : {entry.vehicle_number}",
            f"Type       : {entry.vehicle_type}",
            f"Slot       : {entry.slot_number}",
            f"Entry Time : {format_datetime(entry.entry_time)}",
            f"Exit Time  : {format_datetime(entry.exit_time)}",
            f"Duration   : {entry.duration_str}",
            "-" * 40,
            f"Payment Mode : {payment_method}",
            f"Amount Paid  : {format_currency(entry.fee_amount)}",
            "=" * 40,
            "Thank you for parking with us!".center(40),
            "=" * 40,
        ]
        return "\n".join(lines)


payment_manager = PaymentManager()
