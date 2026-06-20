# Viva Questions & Answers

## General / Project Overview

**Q1. What problem does your project solve?**
It digitizes parking lot management — replacing manual paper registers
with automatic slot allocation, fee calculation, and reporting,
reducing human error and giving management real-time visibility into
occupancy and revenue.

**Q2. Why did you choose Python, Tkinter, and SQLite?**
Python is beginner-friendly and has strong standard-library support.
Tkinter ships with Python so no extra GUI framework installation is
needed. SQLite is a serverless, file-based database — perfect for a
single-counter desktop application with no separate DB server to
configure.

**Q3. What architecture did you follow, and why?**
MVC (Model-View-Controller). Models (`models.py`, `database.py`)
handle data; Controllers (`auth.py`, `parking_manager.py`,
`payment_manager.py`, `report_manager.py`) hold business logic; Views
(the GUI files) only render widgets and forward user actions to
controllers. This separation means the GUI could be replaced (e.g.
with a web frontend) without rewriting any business logic.

## Database

**Q4. Why is `vehicle_entries` separate from `payments`?**
Because they represent different concerns: a vehicle's parking session
versus the financial transaction for it. Separating them also makes it
possible (in the future) to support partial payments or refunds
without changing the entry table.

**Q5. How do you prevent two vehicles from being assigned to the same slot?**
`vehicle_entry()` only queries slots where `status = 'FREE'` and
immediately updates that slot's status to `'OCCUPIED'` in the same
operation. Combined with running on a single-threaded Tkinter event
loop, this prevents race conditions in this desktop deployment.

**Q6. How are foreign keys enforced?**
`PRAGMA foreign_keys = ON` is set on every database connection, and
each foreign key (`slot_id`, `created_by`, `entry_id`) is declared in
`database.sql`.

## Security

**Q7. How are passwords protected?**
Using `bcrypt`, a slow, salted hashing algorithm designed for
passwords. The plain-text password is never stored — only the bcrypt
hash. Verification uses `bcrypt.checkpw()`, which re-hashes the
attempted password with the same embedded salt and compares.

**Q8. Why not use MD5 or SHA-256 directly for passwords?**
Those are fast, general-purpose hash functions designed for data
integrity, not passwords — they're vulnerable to brute-force and
rainbow-table attacks. bcrypt is intentionally slow and includes a
random salt per password, making large-scale cracking impractical.

## Business Logic

**Q9. How is the parking fee calculated?**
Each vehicle type has a first-hour rate and an additional-hour rate
(see `config.py`). The duration is rounded UP to the next whole hour
(any part of an hour counts as a full hour), then:
`fee = first_hour_rate + (hours - 1) × additional_hour_rate`,
with a configurable minimum fee floor.

**Q10. What happens if no slots are available?**
`vehicle_entry()` returns `(False, "No free slots available...", None)`
and the GUI shows this as an error message — no database row is
created, so no inconsistent state results.

**Q11. How do you generate a unique receipt number?**
`generate_receipt_number()` combines the current date with a 4-character
random alphanumeric suffix, e.g. `RCPT-20260618-7F3K`, and it's stored
with a `UNIQUE` constraint in the `payments` table.

## GUI / General Software Engineering

**Q12. Why use `tk.Toplevel` for sub-screens instead of separate `Tk()` windows?**
Only one `Tk()` root window should exist per Tkinter application.
Secondary windows (Vehicle Entry, Exit, Status, Reports) are
`Toplevel` widgets, which are children of the root and share its event
loop correctly.

**Q13. How is input validated?**
`utils.py` contains regex-based validators (`validate_vehicle_number`,
`validate_phone`) that every GUI form calls before passing data to the
business logic layer — the principle of "never trust user input."

**Q14. How would you scale this to multiple parking locations?**
Add a `branches` table, add a `branch_id` foreign key to slots and
entries, and move from SQLite to a client-server database (e.g.
PostgreSQL) so multiple counters can connect concurrently.

**Q15. What testing did you do?**
Automated unit tests (`tests/test_core.py`) cover authentication,
vehicle entry/exit cycles, duplicate-entry prevention, and fee
calculation, run via Python's built-in `unittest` framework. Manual
GUI testing is documented in `Test_Cases.md`.

**Q16. What would you improve given more time?**
ANPR (camera-based number plate recognition), printer-based receipts,
monthly subscription passes, and a proper multi-user network
deployment with role-based admin user management UI.
