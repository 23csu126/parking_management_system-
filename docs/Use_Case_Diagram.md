# Use Case Diagram

```mermaid
flowchart LR
    Operator([Operator])
    Admin([Admin])

    subgraph SPMS [Smart Parking Management System]
        UC1((Login / Register))
        UC2((Register Vehicle Entry))
        UC3((Process Vehicle Exit))
        UC4((Search Vehicle))
        UC5((View Parking Status))
        UC6((Generate Reports))
        UC7((Export History to CSV))
        UC8((Manage Users))
    end

    Operator --> UC1
    Operator --> UC2
    Operator --> UC3
    Operator --> UC4
    Operator --> UC5

    Admin --> UC1
    Admin --> UC5
    Admin --> UC6
    Admin --> UC7
    Admin --> UC8
```

## Explanation

- **Operator** is the primary day-to-day user: logs in, registers
  vehicle entries/exits, searches for vehicles, and checks live status.
- **Admin** has all Operator capabilities plus access to revenue
  reports, CSV export, and (in future versions) user management.
- Both actors share the **Login/Register** use case, since the
  authentication screen is common to all roles.
