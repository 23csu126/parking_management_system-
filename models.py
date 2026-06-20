"""
models.py
---------
The "Model" layer of our MVC architecture.

These are plain Python dataclasses that represent a single row from the
database as a typed Python object. They contain NO database logic
themselves (that lives in database.py / the manager classes) - they are
pure data containers, which makes them easy to test and reason about.

Using dataclasses instead of raw sqlite3.Row everywhere gives us:
    - Autocomplete / type hints in the IDE
    - A single place to add convenience properties (e.g. duration_str)
    - Decoupling: GUI code talks to these objects, not to SQL rows.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class User:
    user_id: int
    username: str
    full_name: str
    role: str
    is_active: bool = True

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"


@dataclass
class ParkingSlot:
    slot_id: int
    slot_number: str
    floor: int
    vehicle_type: str
    status: str  # 'FREE' or 'OCCUPIED'

    @property
    def is_free(self) -> bool:
        return self.status == "FREE"


@dataclass
class VehicleEntry:
    entry_id: int
    vehicle_number: str
    vehicle_type: str
    owner_name: Optional[str]
    phone_number: Optional[str]
    slot_id: int
    entry_time: str          # stored as ISO string from SQLite
    exit_time: Optional[str]
    fee_amount: float
    payment_status: str      # 'PENDING' or 'PAID'
    status: str              # 'PARKED' or 'EXITED'
    slot_number: Optional[str] = None  # populated by JOIN queries for display

    @property
    def entry_datetime(self) -> datetime:
        return datetime.strptime(self.entry_time, "%Y-%m-%d %H:%M:%S")

    @property
    def duration_str(self) -> str:
        """Human-readable parked duration, used in receipts and the GUI."""
        end = (
            datetime.strptime(self.exit_time, "%Y-%m-%d %H:%M:%S")
            if self.exit_time
            else datetime.now()
        )
        delta = end - self.entry_datetime
        hours, remainder = divmod(int(delta.total_seconds()), 3600)
        minutes = remainder // 60
        return f"{hours}h {minutes}m"


@dataclass
class Payment:
    payment_id: int
    entry_id: int
    receipt_number: str
    amount: float
    payment_method: str
    payment_time: str


def row_to_user(row) -> User:
    """Converts a sqlite3.Row from the `users` table into a User object."""
    return User(
        user_id=row["user_id"],
        username=row["username"],
        full_name=row["full_name"],
        role=row["role"],
        is_active=bool(row["is_active"]),
    )


def row_to_slot(row) -> ParkingSlot:
    return ParkingSlot(
        slot_id=row["slot_id"],
        slot_number=row["slot_number"],
        floor=row["floor"],
        vehicle_type=row["vehicle_type"],
        status=row["status"],
    )


def row_to_entry(row) -> VehicleEntry:
    return VehicleEntry(
        entry_id=row["entry_id"],
        vehicle_number=row["vehicle_number"],
        vehicle_type=row["vehicle_type"],
        owner_name=row["owner_name"],
        phone_number=row["phone_number"],
        slot_id=row["slot_id"],
        entry_time=row["entry_time"],
        exit_time=row["exit_time"],
        fee_amount=row["fee_amount"],
        payment_status=row["payment_status"],
        status=row["status"],
        slot_number=row["slot_number"] if "slot_number" in row.keys() else None,
    )
