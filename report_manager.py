"""
report_manager.py
-------------------
Generates analytical data for the Reports screen: revenue totals,
vehicle counts, and CSV export of historical records. Separated from
parking_manager.py because reporting is a distinct concern (read-only,
aggregate queries) from day-to-day transactional operations.
"""

import csv
import os
from database import db
from config import REPORTS_DIR


class ReportManager:

    def get_revenue_summary(self, date_from: str = None, date_to: str = None):
        """
        Returns total revenue and vehicle count, optionally filtered by a
        date range (format 'YYYY-MM-DD'). If no range given, returns totals
        for ALL records.
        """
        query = """
            SELECT COUNT(*) AS total_vehicles,
                   COALESCE(SUM(fee_amount), 0) AS total_revenue
            FROM vehicle_entries
            WHERE status = 'EXITED'
        """
        params = []
        if date_from:
            query += " AND date(exit_time) >= ?"
            params.append(date_from)
        if date_to:
            query += " AND date(exit_time) <= ?"
            params.append(date_to)

        row = db.fetch_one(query, tuple(params))
        return dict(row)

    def get_revenue_by_vehicle_type(self):
        rows = db.fetch_all(
            """SELECT vehicle_type, COUNT(*) AS count, COALESCE(SUM(fee_amount),0) AS revenue
               FROM vehicle_entries WHERE status='EXITED'
               GROUP BY vehicle_type"""
        )
        return [dict(r) for r in rows]

    def get_daily_revenue(self, days: int = 7):
        """Revenue grouped by day, for the last N days - useful for a trend chart."""
        rows = db.fetch_all(
            """SELECT date(exit_time) AS day, COALESCE(SUM(fee_amount),0) AS revenue,
                      COUNT(*) AS vehicles
               FROM vehicle_entries
               WHERE status = 'EXITED' AND exit_time >= datetime('now', ?)
               GROUP BY date(exit_time)
               ORDER BY day""",
            (f"-{days} days",),
        )
        return [dict(r) for r in rows]

    def export_history_csv(self, filename: str = "parking_history.csv") -> str:
        """
        Exports the full vehicle entry/exit history to a CSV file inside the
        reports/ folder and returns the absolute path so the GUI can show it.
        """
        rows = db.fetch_all(
            """SELECT ve.entry_id, ve.vehicle_number, ve.vehicle_type, ps.slot_number,
                      ve.owner_name, ve.phone_number, ve.entry_time, ve.exit_time,
                      ve.fee_amount, ve.payment_status, ve.status
               FROM vehicle_entries ve
               JOIN parking_slots ps ON ve.slot_id = ps.slot_id
               ORDER BY ve.entry_time DESC"""
        )
        filepath = os.path.join(REPORTS_DIR, filename)
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Entry ID", "Vehicle Number", "Type", "Slot", "Owner", "Phone",
                "Entry Time", "Exit Time", "Fee", "Payment Status", "Status",
            ])
            for r in rows:
                writer.writerow(list(r))
        return filepath


report_manager = ReportManager()
