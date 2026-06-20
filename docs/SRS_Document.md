# Software Requirements Specification (SRS)
## Smart Parking Management System

**Version:** 1.0  **Date:** June 2026

---

## 1. Introduction

### 1.1 Purpose
This document specifies the functional and non-functional requirements
for the Smart Parking Management System (SPMS), a desktop application
that automates vehicle entry/exit, slot allocation, fee calculation,
and reporting for a parking facility.

### 1.2 Scope
The system replaces manual, paper-based parking logs with a digital
solution that:
- Tracks every parking slot's occupancy in real time.
- Calculates parking fees automatically based on duration.
- Maintains a searchable history of every vehicle visit.
- Produces revenue and occupancy reports for management.

### 1.3 Intended Audience
College evaluators, project mentors, recruiters reviewing the
portfolio project, and any developer extending the system.

### 1.4 Definitions
| Term | Meaning |
|------|---------|
| Slot | A single physical parking space |
| Entry | The act of a vehicle arriving and being assigned a slot |
| Exit | The act of a vehicle leaving and paying its fee |
| Operator | A staff user who manages day-to-day entries/exits |
| Admin | A user with full system access |

---

## 2. Overall Description

### 2.1 Product Perspective
SPMS is a standalone desktop application (no internet/server required).
It uses a local SQLite database file, making it easy to deploy on a
single machine at a parking facility's reception counter.

### 2.2 User Classes
- **Admin**: manages users, views all reports, full access.
- **Operator**: handles vehicle entry/exit, views status, limited reports.

### 2.3 Operating Environment
- OS: Windows / Linux / macOS
- Runtime: Python 3.12+
- Libraries: Tkinter (GUI, bundled with Python), SQLite3 (bundled),
  bcrypt (installed via pip)

### 2.4 Assumptions & Dependencies
- A single facility/branch is managed per database file.
- The machine has Python 3.12+ installed.
- Only one instance of the application runs against the database file
  at a time (typical for a single-counter desktop deployment).

---

## 3. Functional Requirements

| ID | Requirement |
|----|-------------|
| FR-1 | The system shall allow a user to register a new account with a hashed password. |
| FR-2 | The system shall authenticate users via username/password before granting access. |
| FR-3 | The system shall allocate the next available free slot matching the vehicle's type on entry. |
| FR-4 | The system shall reject entry if no free slot of the required type exists. |
| FR-5 | The system shall reject a duplicate entry for a vehicle already marked as parked. |
| FR-6 | The system shall calculate the parking fee automatically using configured hourly rates. |
| FR-7 | The system shall mark the slot as free again upon vehicle exit. |
| FR-8 | The system shall generate a unique receipt number for every completed payment. |
| FR-9 | The system shall allow searching for a vehicle by partial vehicle number. |
| FR-10 | The system shall display real-time slot occupancy (free vs. occupied). |
| FR-11 | The system shall generate revenue reports, optionally filtered by date range. |
| FR-12 | The system shall export the full parking history to a CSV file. |

## 4. Non-Functional Requirements

| Category | Requirement |
|----------|-------------|
| Security | Passwords must be stored using bcrypt hashing, never in plain text. |
| Usability | All forms must validate input and show clear error messages. |
| Performance | Common operations (entry, exit, search) must complete in under 1 second on typical hardware. |
| Reliability | The database must use transactions so a crash mid-operation cannot corrupt slot/entry consistency. |
| Maintainability | Code must follow MVC separation so GUI, business logic, and data access can be modified independently. |
| Portability | The application must run unmodified on Windows, Linux, and macOS. |

## 5. External Interface Requirements
- **GUI**: Tkinter-based windows (Login, Dashboard, Vehicle Entry, Vehicle
  Exit, Parking Status, Reports).
- **Database**: SQLite file, schema defined in `database/database.sql`.
- **File export**: CSV files written to the `reports/` folder.

## 6. System Constraints
- No cloud sync or multi-branch support in v1.0.
- No printer integration; receipts are shown on-screen as text (can be
  copied/saved manually).

## 7. Future Enhancements
- Multi-branch / multi-counter support with a central server database.
- Automatic number-plate recognition (ANPR) via camera integration.
- SMS/email notifications to vehicle owners.
- Online prepaid passes / monthly subscriptions.
