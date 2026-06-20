# User Manual — Smart Parking Management System

## 1. Logging In
1. Launch the application (`python main.py`).
2. On the **Login** tab, enter your username and password.
3. Click **Login**. First-time setup? Use `admin` / `admin123`.
4. To create a new operator account, switch to the **Register** tab,
   fill in your name, username, and password, then click **Create
   Account**.

## 2. The Dashboard
After login you'll see:
- A welcome banner with your name and role.
- Quick occupancy cards (e.g. "8 / 15 occupied") per vehicle type.
- Four large buttons: **Vehicle Entry**, **Vehicle Exit**, **Parking
  Status**, **Reports**.

## 3. Registering a Vehicle Entry
1. Click **Vehicle Entry** on the dashboard.
2. Enter the vehicle number (e.g. `MH12AB1234`) and select the vehicle
   type.
3. Optionally enter the owner's name and phone number.
4. Click **Confirm Entry & Allocate Slot**.
5. The system automatically finds the next free slot of that type and
   shows a confirmation with the slot number.

> If you see "No free slots available," all slots of that vehicle type
> are currently occupied — wait for a vehicle to exit first.

## 4. Processing a Vehicle Exit
1. Click **Vehicle Exit** on the dashboard.
2. Type the vehicle number and click **Find** (or press Enter).
3. Review the displayed entry time, duration, and calculated fee.
4. Select a **Payment Method** (Cash / Card / UPI).
5. Click **Confirm Exit & Collect Payment**.
6. A receipt window appears — note the receipt number for your
   records, then click **Close**.

## 5. Checking Parking Status
Click **Parking Status** to view:
- **Slot Grid** tab: every slot, color-coded (green = free, red =
  occupied).
- **Parked Vehicles** tab: a table of every vehicle currently inside,
  with entry time and duration.

## 6. Viewing Reports
Click **Reports** to see:
- Total revenue and total vehicles served.
- A breakdown of revenue by vehicle type.
- A table of recent history (entry/exit times, fees, status).
- An **Export Full History to CSV** button — the file is saved inside
  the `reports/` folder, which you can open in Excel.

## 7. Logging Out
Click **Logout** in the top-right corner of the dashboard, then confirm.

## 8. Troubleshooting
| Problem | Solution |
|---------|----------|
| "Invalid username or password" | Double-check spelling; usernames are case-insensitive. |
| "No free slots available" | Wait for a vehicle of that type to exit, or increase `SLOT_CONFIG` in `config.py`. |
| Fee looks higher than expected | Remember: any part of an hour is billed as a full hour. |
| App won't start | Make sure Python 3.12+ and `bcrypt` are installed (`pip install -r requirements.txt`). |
