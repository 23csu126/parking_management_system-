# System Flowchart

## Vehicle Entry & Exit Workflow

```mermaid
flowchart TD
    Start([Start]) --> Login{Login Successful?}
    Login -- No --> ShowError[Show Error Message] --> Login
    Login -- Yes --> Dashboard[Show Dashboard]

    Dashboard --> Choice{Operator Chooses}

    Choice -- Vehicle Entry --> E1[Enter Vehicle Details]
    E1 --> E2{Valid Input?}
    E2 -- No --> E1
    E2 -- Yes --> E3{Free Slot Available?}
    E3 -- No --> E4[Show: No Slots Available]
    E3 -- Yes --> E5[Allocate Slot & Save Entry]
    E5 --> Dashboard

    Choice -- Vehicle Exit --> X1[Search Vehicle by Number]
    X1 --> X2{Vehicle Found & Parked?}
    X2 -- No --> X1
    X2 -- Yes --> X3[Calculate Fee by Duration]
    X3 --> X4[Select Payment Method]
    X4 --> X5[Record Payment & Free Slot]
    X5 --> X6[Generate Receipt]
    X6 --> Dashboard

    Choice -- View Status --> S1[Display Slot Grid & Parked List]
    S1 --> Dashboard

    Choice -- Reports --> R1[Display Revenue & History]
    R1 --> R2{Export CSV?}
    R2 -- Yes --> R3[Save CSV to reports/]
    R2 -- No --> Dashboard
    R3 --> Dashboard

    Choice -- Logout --> End([End])
```

## Explanation

This flowchart traces the main operator journey through the
application: authenticate, then branch into one of the four core
workflows (Entry, Exit, Status, Reports), each of which returns back
to the Dashboard so the operator can repeat the cycle for the next
vehicle.
