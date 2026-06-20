# Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    USERS {
        int user_id PK
        string username
        string password_hash
        string full_name
        string role
        string created_at
        int is_active
    }

    PARKING_SLOTS {
        int slot_id PK
        string slot_number
        int floor
        string vehicle_type
        string status
    }

    VEHICLE_ENTRIES {
        int entry_id PK
        string vehicle_number
        string vehicle_type
        string owner_name
        string phone_number
        int slot_id FK
        string entry_time
        string exit_time
        real fee_amount
        string payment_status
        string status
        int created_by FK
    }

    PAYMENTS {
        int payment_id PK
        int entry_id FK
        string receipt_number
        real amount
        string payment_method
        string payment_time
    }

    USERS ||--o{ VEHICLE_ENTRIES : "creates"
    PARKING_SLOTS ||--o{ VEHICLE_ENTRIES : "is occupied by"
    VEHICLE_ENTRIES ||--|| PAYMENTS : "is paid via"
```

## Explanation

- **USERS** records every login account (Admin/Operator). One user can
  create many vehicle entries (`created_by` foreign key).
- **PARKING_SLOTS** is the master list of physical slots. One slot is
  associated with many vehicle entries over time (a 1-to-many history),
  but only ONE active entry at a time (enforced in application logic).
- **VEHICLE_ENTRIES** is the central transactional table — one row per
  visit, from entry to exit.
- **PAYMENTS** has a 1-to-1 relationship with a completed
  `VEHICLE_ENTRIES` row (one payment per visit).
