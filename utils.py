"""
utils.py
--------
Small, stateless helper functions shared across the project.
Keeping them here (instead of copy-pasting in every GUI file) follows
the DRY (Don't Repeat Yourself) principle.
"""

import re
import random
import string
from datetime import datetime


def validate_vehicle_number(number: str) -> bool:
    """
    Validates an Indian-style vehicle number, e.g. MH12AB1234.
    Pattern: 2 letters (state) + 2 digits (RTO code) + 1-2 letters + 4 digits.
    Spaces/hyphens are allowed and stripped before checking.
    """
    if not number:
        return False
    cleaned = number.replace(" ", "").replace("-", "").upper()
    pattern = r"^[A-Z]{2}[0-9]{1,2}[A-Z]{1,2}[0-9]{4}$"
    return bool(re.match(pattern, cleaned))


def validate_phone(phone: str) -> bool:
    """Validates a 10-digit Indian mobile number."""
    if not phone:
        return True  # phone is optional
    return bool(re.match(r"^[6-9]\d{9}$", phone.strip()))


def clean_vehicle_number(number: str) -> str:
    """Normalizes a vehicle number to uppercase, no spaces, for storage/search."""
    return number.replace(" ", "").replace("-", "").upper().strip()


def generate_receipt_number() -> str:
    """
    Generates a unique-looking receipt number, e.g. RCPT-20260618-7F3K
    Combines the date with a random suffix to make collisions practically
    impossible without needing a separate sequence table.
    """
    date_part = datetime.now().strftime("%Y%m%d")
    suffix = "".join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"RCPT-{date_part}-{suffix}"


def format_currency(amount: float) -> str:
    """Formats a number as Indian Rupees, e.g. 1250.0 -> '₹1250.00'."""
    return f"₹{amount:,.2f}"


def format_datetime(dt_string: str) -> str:
    """Converts '2026-06-18 10:30:00' -> '18 Jun 2026, 10:30 AM' for display."""
    try:
        dt = datetime.strptime(dt_string, "%Y-%m-%d %H:%M:%S")
        return dt.strftime("%d %b %Y, %I:%M %p")
    except (ValueError, TypeError):
        return dt_string or "-"


def now_str() -> str:
    """Current timestamp in the format used throughout the database."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
