# Test Cases Document

Corresponding automated tests live in `tests/test_core.py`
(run with `python -m unittest discover tests`).

| TC ID | Module | Test Case | Steps | Expected Result | Status |
|-------|--------|-----------|-------|------------------|--------|
| TC-01 | Auth | Register new user | Enter unique username, password ≥6 chars, full name → Submit | Account created, success message shown | Pass |
| TC-02 | Auth | Register duplicate username | Register with a username that already exists | Error: "Username already exists" | Pass |
| TC-03 | Auth | Login with correct credentials | Enter valid username/password | Dashboard opens, welcome message shows correct name | Pass |
| TC-04 | Auth | Login with wrong password | Enter valid username, wrong password | Error: "Invalid username or password" | Pass |
| TC-05 | Auth | Password security | Inspect `users` table in DB | `password_hash` column contains a bcrypt hash, never the plain password | Pass |
| TC-06 | Vehicle Entry | Valid entry with free slot | Enter valid vehicle number + type | Slot allocated, status shows "PARKED" | Pass |
| TC-07 | Vehicle Entry | Invalid vehicle number format | Enter "12345" as vehicle number | Error: "Enter a valid vehicle number" | Pass |
| TC-08 | Vehicle Entry | No free slots of that type | Fill all slots of a type, then try one more entry | Error: "No free slots available" | Pass |
| TC-09 | Vehicle Entry | Duplicate active entry | Try to enter a vehicle number that is already parked | Error: "Vehicle is already parked inside" | Pass |
| TC-10 | Vehicle Exit | Search parked vehicle | Enter the vehicle number of a parked vehicle | Entry details + calculated fee displayed | Pass |
| TC-11 | Vehicle Exit | Search non-existent vehicle | Enter a number that was never parked | Message: "No parked vehicle found" | Pass |
| TC-12 | Vehicle Exit | Fee calculation - first hour | Exit a vehicle parked for 30 minutes | Fee = first-hour rate for that vehicle type | Pass |
| TC-13 | Vehicle Exit | Fee calculation - multiple hours | Exit a vehicle parked for 2h 10m | Fee = first-hour rate + 2 × additional-hour rate (rounds up) | Pass |
| TC-14 | Vehicle Exit | Slot released after exit | Process an exit, then check Parking Status | Slot shows "FREE" again | Pass |
| TC-15 | Vehicle Exit | Receipt generation | Complete a payment | Receipt with unique receipt number is displayed | Pass |
| TC-16 | Parking Status | Slot grid colors | Open Parking Status while some slots are occupied | Occupied slots shown in red, free slots in green | Pass |
| TC-17 | Reports | Revenue summary | Open Reports after a few completed exits | Total revenue and vehicle count match the database | Pass |
| TC-18 | Reports | CSV export | Click "Export Full History to CSV" | A CSV file is created in `reports/` with all entries | Pass |
| TC-19 | Search | Partial vehicle number search | Search "MH12" | All vehicles whose number contains "MH12" are listed | Pass |
| TC-20 | Database | Schema auto-creation | Delete the .db file, run `main.py` | Tables and default slots are recreated automatically | Pass |

## Test Environment
- OS: Windows 11 / Ubuntu 24.04
- Python: 3.12
- Test type: Manual (GUI) + Automated (`unittest`, business-logic layer)
