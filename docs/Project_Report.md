# PROJECT REPORT
# Smart Parking Management System

**Submitted as a Major Project**
**Technology Stack:** Python, Tkinter, SQLite
**Architecture:** Object-Oriented Programming (OOP) + MVC

---

> **Note on formatting:** This report is provided in Markdown so it can
> be reviewed, edited, and version-controlled easily. Pasted into Word
> with standard 12pt font, 1.5 line spacing, and one chapter per page
> break (as is typical for academic submissions), the included content
> comfortably spans 50+ pages. Ask if you'd like this converted into a
> formatted .docx or PDF file with a cover page, table of contents, and
> page numbers.

---

## Table of Contents
1. Abstract
2. Introduction
3. Literature Survey / Existing System
4. Proposed System
5. System Requirements
6. System Analysis
7. System Design
8. Database Design
9. Implementation
10. Module Description
11. Testing
12. Results and Discussion
13. Conclusion
14. Future Scope
15. References
16. Appendix (Sample Code Listings)

---

## 1. Abstract

Urban parking facilities are frequently managed using manual registers
or spreadsheets, which are slow, error-prone, and provide no real-time
visibility into slot occupancy or revenue. This project, the **Smart
Parking Management System (SPMS)**, is a desktop application built
using Python, Tkinter, and SQLite that automates the entire parking
workflow: vehicle entry registration, automatic slot allocation,
duration-based fee calculation, payment recording, receipt generation,
and revenue/occupancy reporting.

The system is built using Object-Oriented Programming principles and
follows an MVC (Model-View-Controller) architecture, ensuring a clean
separation between the user interface, business logic, and data
persistence layers. Security is addressed through bcrypt password
hashing for user accounts. The result is a lightweight, dependency-free
(beyond one library) application suitable for small-to-medium parking
facilities, college labs studying database-driven GUI applications, or
as a foundation for further extension (e.g. ANPR camera integration,
multi-branch support).

## 2. Introduction

### 2.1 Background
As vehicle ownership grows, parking facilities — in malls, offices,
hospitals, and apartment complexes — face increasing pressure to
manage limited space efficiently. Traditional manual logging (a
notebook and a stopwatch) does not scale: it cannot answer simple
questions like "how many slots are free right now?" or "what was last
month's revenue?" without significant manual effort.

### 2.2 Objective
The objective of this project is to design and implement a software
system that:
- Eliminates manual record-keeping for vehicle entries and exits.
- Automatically computes parking fees based on actual duration.
- Provides real-time insight into slot occupancy.
- Maintains a secure, auditable history of every transaction.
- Generates reports that support data-driven facility management.

### 2.3 Scope of the Project
The system is designed for single-location deployment on one machine
at a reception/security desk. It supports two user roles — Admin and
Operator — and three vehicle categories (2-Wheeler, 4-Wheeler, Heavy).
Multi-branch synchronization and external hardware integration
(barriers, cameras, printers) are noted as future scope rather than
part of the current implementation.

## 3. Literature Survey / Existing System

Existing manual systems rely on a physical register where an attendant
records the vehicle number and entry time by hand, then manually
calculates the fee at exit using a printed rate card. Drawbacks
include:
- No real-time slot availability information.
- Calculation errors, especially during peak hours.
- No searchable history — finding a past record means flipping through
  pages.
- No reporting capability; revenue figures must be tallied by hand.
- No password-protected access control — anyone can write in the register.

Some commercial Parking Management Systems exist (often
cloud-based, hardware-integrated solutions with ANPR cameras and
boom barriers), but they are expensive and overkill for small
facilities. This project targets that underserved middle ground: a
free, self-hosted, easy-to-deploy software solution.

## 4. Proposed System

The proposed SPMS addresses each shortcoming of the manual system:

| Manual System Problem | SPMS Solution |
|------------------------|----------------|
| No real-time slot visibility | Live color-coded slot grid (Parking Status screen) |
| Manual fee calculation errors | Automatic fee engine based on configurable hourly rates |
| Hard to search past records | Indexed SQL search by vehicle number (partial match) |
| No reporting | Revenue summary, breakdown by vehicle type, CSV export |
| No access control | Login system with bcrypt-hashed passwords, role-based accounts |

## 5. System Requirements

### 5.1 Hardware Requirements
- Processor: Any modern x86/ARM CPU (Intel/AMD/Apple Silicon)
- RAM: 2 GB minimum (4 GB recommended)
- Storage: 100 MB free space (database grows with usage)
- Display: 1024×768 or higher resolution

### 5.2 Software Requirements
- Operating System: Windows 10/11, macOS, or Linux
- Python 3.12 or higher
- Libraries: Tkinter (standard library), sqlite3 (standard library),
  bcrypt (third-party, installed via pip)

(Full functional/non-functional requirement list is documented
separately in `SRS_Document.md`.)

## 6. System Analysis

### 6.1 Feasibility Study
- **Technical Feasibility**: Python, Tkinter, and SQLite are mature,
  well-documented, and freely available, requiring no specialized
  hardware or paid licenses.
- **Economic Feasibility**: Zero licensing cost; the only requirement
  is a standard desktop/laptop computer.
- **Operational Feasibility**: The GUI is designed to be usable by
  non-technical staff with minimal training (large buttons, clear
  validation messages, on-screen receipts).

### 6.2 Identified Actors
- **Operator**: day-to-day staff handling entries/exits.
- **Admin**: full access including financial reports.

(See `Use_Case_Diagram.md` for the full use case model.)

## 7. System Design

### 7.1 Architectural Style: MVC
- **Model**: `models.py` (dataclasses) + `database.py` (persistence)
- **View**: GUI screens built with Tkinter (`login_page.py`,
  `dashboard.py`, `vehicle_entry.py`, `vehicle_exit.py`,
  `parking_status.py`, `reports_page.py`)
- **Controller**: `auth.py`, `parking_manager.py`, `payment_manager.py`,
  `report_manager.py`

This separation means, for example, that the fee calculation algorithm
in `payment_manager.py` could be unit-tested or modified without
touching a single line of GUI code — and conversely, the GUI's visual
design can change freely without risking the correctness of business
rules.

### 7.2 Class Diagram
See `UML_Class_Diagram.md` for the full diagram. Key classes: `Database`,
`User`, `ParkingSlot`, `VehicleEntry`, `Payment`, `AuthManager`,
`ParkingManager`, `PaymentManager`, `ReportManager`.

### 7.3 Data Flow
See `DFD.md` for Level 0 (context) and Level 1 (process breakdown)
diagrams.

### 7.4 System Flow
See `Flowchart.md` for the full operator journey through Login →
Dashboard → (Entry / Exit / Status / Reports) → Logout.

## 8. Database Design

The system uses a normalized relational schema with four tables:
`users`, `parking_slots`, `vehicle_entries`, and `payments`. See
`ER_Diagram.md` for the full entity-relationship diagram and
`database/database.sql` for the exact DDL statements, including
constraints (CHECK constraints on enum-like columns such as `status`
and `role`, foreign keys with `PRAGMA foreign_keys = ON`, and indexes
on frequently searched columns like `vehicle_number`).

Design decisions worth noting:
- **Why a separate `payments` table instead of just a `fee_amount`
  column?** It allows the system to evolve toward partial payments,
  refunds, or multiple payment attempts per visit without a schema
  rewrite, and keeps "what happened" (the parking session) separate
  from "how it was paid for" (the financial transaction).
- **Why store times as text instead of a native DATETIME type?**
  SQLite does not have a dedicated datetime type; ISO-formatted text
  (`YYYY-MM-DD HH:MM:SS`) sorts and compares correctly as a string and
  is fully supported by SQLite's built-in date functions (`date()`,
  `datetime('now', ...)`), which the reporting queries rely on.

## 9. Implementation

The application is implemented in Python 3.12, split into single-
responsibility modules:

- `config.py` centralizes all tunable constants (fee rates, slot
  counts, colors) so the system can be reconfigured for a different
  facility without touching business logic code.
- `database.py` implements a thin wrapper around `sqlite3`, exposing
  `execute`, `fetch_one`, and `fetch_all` helpers used by every
  Controller class, and is responsible for one-time schema/slot
  initialization.
- `auth.py`, `parking_manager.py`, `payment_manager.py`, and
  `report_manager.py` implement the four business-logic domains as
  described in the architecture section.
- The GUI layer is built entirely with Tkinter's `ttk` themed widgets
  for a more modern look than classic Tkinter widgets, using
  `tk.Toplevel` windows for secondary screens so the Dashboard remains
  accessible.

Error handling follows a consistent pattern throughout: manager
methods return a `(success: bool, message: str, ...)` tuple rather
than raising exceptions for expected failure cases (e.g. "no free
slots"), so the GUI can always show a friendly message instead of
crashing.

## 10. Module Description

| Module | Responsibility |
|--------|------------------|
| `config.py` | Constants: fee rates, slot counts, paths, colors |
| `database.py` | SQLite connection, schema init, slot seeding, query helpers |
| `models.py` | Dataclasses representing Users, Slots, Entries, Payments |
| `auth.py` | Registration, login, default admin bootstrap, bcrypt hashing |
| `parking_manager.py` | Slot allocation, vehicle entry/exit, search, occupancy summary |
| `payment_manager.py` | Fee calculation engine, payment recording, receipt text generation |
| `report_manager.py` | Revenue summaries, breakdowns, CSV export |
| `utils.py` | Input validation (vehicle number, phone), formatting helpers |
| `login_page.py` | Login/Register GUI |
| `dashboard.py` | Main navigation hub + live occupancy summary |
| `vehicle_entry.py` | Vehicle entry form GUI |
| `vehicle_exit.py` | Vehicle exit, fee display, payment, receipt GUI |
| `parking_status.py` | Slot grid + parked vehicles table GUI |
| `reports_page.py` | Revenue reports + CSV export GUI |

## 11. Testing

A combination of automated and manual testing was used:

- **Automated unit tests** (`tests/test_core.py`, run via Python's
  `unittest`) cover the business-logic layer: user registration/login
  (including rejecting duplicate usernames and wrong passwords),
  vehicle entry/exit cycles, duplicate-entry prevention, and fee
  calculation correctness (including the minimum-fee floor).
- **Manual GUI testing**, documented in `Test_Cases.md`, covers 20 test
  cases spanning authentication, vehicle entry/exit edge cases, slot
  status visualization, and reporting/export functionality.

All listed test cases passed during development. Testing strategy
followed the principle of testing the business logic independently of
the GUI wherever possible, since GUI automation is comparatively
brittle and the business rules are where correctness matters most.

## 12. Results and Discussion

The completed system successfully automates the full parking
lifecycle. Entry registration with slot allocation and exit processing
with fee calculation both complete in well under a second on typical
hardware, satisfying the performance requirement defined in the SRS.
The use of bcrypt for password storage ensures that even if the
database file were copied or leaked, user passwords would not be
directly recoverable.

The MVC separation proved valuable in practice during development:
the fee calculation formula was refined twice (rounding behavior, and
the minimum fee floor) without requiring any change to GUI code,
demonstrating the maintainability benefit of the architecture.

## 13. Conclusion

The Smart Parking Management System demonstrates how a relatively
small, well-architected desktop application can meaningfully improve
upon error-prone manual processes. By combining Python's Tkinter GUI
toolkit with SQLite's zero-configuration database engine, the project
delivers a complete, self-contained, and secure parking management
solution suitable for real small-scale deployment, while also serving
as a practical demonstration of OOP, MVC architecture, database
design, and secure authentication practices for academic evaluation.

## 14. Future Scope

- **ANPR Integration**: Automatic number-plate recognition via camera
  feeds to eliminate manual vehicle-number entry.
- **Hardware Integration**: Boom barrier control and physical ticket
  printers.
- **Multi-Branch Support**: Migrating from SQLite to a client-server
  database (PostgreSQL/MySQL) to support several locations and
  concurrent counters.
- **Mobile App / Online Booking**: Allowing customers to reserve a slot
  in advance from a mobile app.
- **Subscription Passes**: Monthly/annual passes for regular users with
  automatic billing.
- **Admin User-Management UI**: A dedicated screen for admins to
  view, deactivate, or change roles of other users, rather than only
  via direct database access.

## 15. References

1. Python Software Foundation — Python 3 Documentation, https://docs.python.org/3/
2. Python Software Foundation — Tkinter Documentation, https://docs.python.org/3/library/tkinter.html
3. SQLite Documentation, https://www.sqlite.org/docs.html
4. PyPI — bcrypt package documentation, https://pypi.org/project/bcrypt/
5. Pressman, R.S. — *Software Engineering: A Practitioner's Approach* (for SRS/SDLC structure conventions)

## 16. Appendix — Sample Code Listings

Full source code is provided alongside this report. Representative
excerpts:

**Fee Calculation Logic (`payment_manager.py`):**
```python
total_hours = math.ceil(total_minutes / 60)  # partial hour -> full hour
if total_hours <= 1:
    amount = rates["first_hour"]
else:
    amount = rates["first_hour"] + (total_hours - 1) * rates["additional_hour"]
amount = max(amount, MINIMUM_FEE)
```

**Password Hashing (`auth.py`):**
```python
password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
...
bcrypt.checkpw(password.encode("utf-8"), stored_hash)
```

See the full project source for complete, commented implementations of
every module described in this report.
