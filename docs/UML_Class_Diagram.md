# UML Class Diagram

```mermaid
classDiagram
    class Database {
        -conn
        +execute(query, params)
        +fetch_one(query, params)
        +fetch_all(query, params)
        +close()
    }

    class User {
        +int user_id
        +str username
        +str full_name
        +str role
        +bool is_active
        +is_admin() bool
    }

    class ParkingSlot {
        +int slot_id
        +str slot_number
        +int floor
        +str vehicle_type
        +str status
        +is_free() bool
    }

    class VehicleEntry {
        +int entry_id
        +str vehicle_number
        +str vehicle_type
        +str entry_time
        +str exit_time
        +float fee_amount
        +str status
        +duration_str() str
    }

    class Payment {
        +int payment_id
        +int entry_id
        +str receipt_number
        +float amount
        +str payment_method
    }

    class AuthManager {
        +register(username, password, full_name, role) tuple
        +login(username, password) tuple
        +ensure_default_admin()
    }

    class ParkingManager {
        +vehicle_entry(...) tuple
        +process_exit(entry_id, fee_amount) tuple
        +search_vehicle(keyword) list
        +get_occupancy_summary() list
    }

    class PaymentManager {
        +calculate_fee(vehicle_type, entry_time) dict
        +record_payment(entry_id, amount, method) str
        +get_receipt_text(entry, receipt_number, method) str
    }

    class ReportManager {
        +get_revenue_summary(date_from, date_to) dict
        +export_history_csv(filename) str
    }

    AuthManager --> Database
    ParkingManager --> Database
    PaymentManager --> Database
    ReportManager --> Database
    ParkingManager ..> ParkingSlot : manages
    ParkingManager ..> VehicleEntry : creates
    PaymentManager ..> Payment : creates
    AuthManager ..> User : creates
```

## Explanation

This diagram reflects the actual OOP design used in the codebase:
- **Database** is the only class that talks to SQLite directly.
- **AuthManager, ParkingManager, PaymentManager, ReportManager** are
  Controller classes; each is instantiated once as a module-level
  singleton (e.g. `auth_manager`, `parking_manager`) and imported
  wherever needed.
- **User, ParkingSlot, VehicleEntry, Payment** are Model dataclasses
  with no database logic of their own — pure data + convenience
  properties (e.g. `duration_str()`).
- GUI classes (not shown here, see Use Case diagram) depend on the
  Controller classes only, never on `Database` directly.
