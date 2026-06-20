# 🚗 Smart Parking Management System

A desktop Parking Management System built with **Python, Tkinter, SQLite**,
following **OOP** principles and an **MVC-style architecture**. Built as a
college major project / portfolio project, but structured like a real,
maintainable application.

## Features

- Secure Login & Registration (bcrypt password hashing)
- Role-based accounts (Admin / Operator)
- Vehicle Entry with automatic slot allocation
- Vehicle Exit with automatic fee calculation
- Live Parking Status (slot grid + parked vehicles table)
- Vehicle Search (active + historical)
- Revenue & Occupancy Reports, CSV export
- Auto-generated payment receipts

## Tech Stack

| Layer        | Technology              |
|--------------|--------------------------|
| Language     | Python 3.12+             |
| GUI          | Tkinter (ttk widgets)    |
| Database     | SQLite 3                 |
| Security     | bcrypt password hashing  |
| Architecture | OOP + MVC                |

## Project Structure

```
ParkingManagementSystem/
│
├── main.py                # Entry point
├── config.py               # All constants (rates, slot counts, paths)
├── database.py              # DB connection + schema init (Model infra)
├── models.py                 # Dataclasses: User, ParkingSlot, VehicleEntry, Payment
├── auth.py                    # Login / Register logic (Controller)
├── parking_manager.py          # Entry/Exit/Slot logic (Controller)
├── payment_manager.py           # Fee calculation, receipts (Controller)
├── report_manager.py             # Revenue/occupancy reports (Controller)
├── utils.py                       # Validation & formatting helpers
│
├── login_page.py        ─┐
├── dashboard.py           │
├── vehicle_entry.py       │  GUI screens (View)
├── vehicle_exit.py        │
├── parking_status.py      │
├── reports_page.py       ─┘
│
├── database/
│   └── database.sql       # Full SQL schema
├── reports/                # CSV exports land here
├── docs/                    # SRS, diagrams, test cases, manuals
├── tests/                    # Unit tests
├── requirements.txt
└── README.md
```

> Note: core logic modules are kept flat at the project root for simple,
> explicit imports (a common, acceptable pattern for small-to-medium
> Tkinter apps). The `database/`, `reports/`, `docs/`, and `tests/`
> folders hold non-code or generated assets.

## Architecture (MVC mapping)

- **Model**: `models.py` (data classes) + `database.py` (persistence)
- **Controller**: `auth.py`, `parking_manager.py`, `payment_manager.py`, `report_manager.py`
- **View**: `login_page.py`, `dashboard.py`, `vehicle_entry.py`, `vehicle_exit.py`, `parking_status.py`, `reports_page.py`

GUI files never run SQL directly — they call Controller methods, which
return plain Python objects/booleans. This keeps the GUI swappable
(e.g. you could replace Tkinter with a web frontend later without
touching the business logic at all).

## Installation

```bash
# 1. Clone / unzip the project, then enter the folder
cd ParkingManagementSystem

# 2. (Recommended) create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python main.py
```

The SQLite database and default parking slots are created automatically
on first run. No manual database setup is required.

## Default Login

```
Username: admin
Password: admin123
```
(Change this password after first login in a real deployment.)

## Fee Structure (editable in `config.py`)

| Vehicle Type | First Hour | Each Additional Hour |
|--------------|-----------|------------------------|
| 2-Wheeler    | ₹10       | ₹5                      |
| 4-Wheeler    | ₹20       | ₹10                     |
| Heavy        | ₹50       | ₹25                     |

## Running Tests

```bash
python -m unittest discover tests
```

## Documentation

See the `docs/` folder for the SRS document, ER/UML/DFD diagrams,
flowchart, test cases, user manual, installation guide, and viva
questions & answers.

## License

This project is provided for educational purposes (college submission,
internship, or portfolio use).
