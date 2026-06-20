# Data Flow Diagrams (DFD)

## Level 0 — Context Diagram

```mermaid
flowchart LR
    Operator[Operator / Admin]
    SPMS((Smart Parking\nManagement System))
    DB[(SQLite Database)]

    Operator -- "Login, Vehicle Entry/Exit, Report Requests" --> SPMS
    SPMS -- "Status, Receipts, Reports" --> Operator
    SPMS <--> DB
```

## Level 1 — Detailed Process Breakdown

```mermaid
flowchart TD
    User[Operator / Admin]

    P1[1.0 Authenticate User]
    P2[2.0 Register Vehicle Entry]
    P3[3.0 Process Vehicle Exit]
    P4[4.0 Calculate Fee]
    P5[5.0 Generate Reports]

    D1[(users)]
    D2[(parking_slots)]
    D3[(vehicle_entries)]
    D4[(payments)]

    User -- credentials --> P1
    P1 <--> D1
    P1 -- session/user --> User

    User -- vehicle details --> P2
    P2 <--> D2
    P2 --> D3
    P2 -- slot assigned --> User

    User -- vehicle number --> P3
    P3 --> P4
    P4 <--> D3
    P3 --> D4
    P3 --> D2
    P3 -- receipt --> User

    User -- date range --> P5
    P5 <--> D3
    P5 <--> D4
    P5 -- report/CSV --> User
```

## Explanation

- **Level 0** shows the system as a single black box exchanging data
  with the Operator/Admin and the database.
- **Level 1** decomposes the system into its five major processes
  (Authenticate, Register Entry, Process Exit, Calculate Fee, Generate
  Reports), each reading/writing specific tables. This maps directly
  onto `auth.py`, `parking_manager.py`, and `payment_manager.py` /
  `report_manager.py` in the codebase.
