# Installation Guide

## 1. Prerequisites
- **Python 3.12 or higher** — download from https://www.python.org/downloads/
  - On Windows, check "Add Python to PATH" during installation.
  - Verify with: `python --version`
- Tkinter and SQLite3 ship with standard Python installations on
  Windows/macOS. On some Linux distros, install Tkinter separately:
  ```bash
  sudo apt-get install python3-tk
  ```

## 2. Get the Project Files
Unzip/copy the `ParkingManagementSystem` folder to your machine, e.g.
`C:\Projects\ParkingManagementSystem` or `~/Projects/ParkingManagementSystem`.

## 3. (Recommended) Create a Virtual Environment
```bash
cd ParkingManagementSystem
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate
```

## 4. Install Dependencies
```bash
pip install -r requirements.txt
```
This installs `bcrypt`, the only third-party dependency.

## 5. Run the Application
```bash
python main.py
```
On first launch, the system will:
- Create `database/parking_system.db`
- Create all tables from `database/database.sql`
- Seed default parking slots (20 × 2-Wheeler, 15 × 4-Wheeler, 5 × Heavy)
- Create a default admin account: `admin` / `admin123`

## 6. Verify the Installation
Run the automated test suite:
```bash
python -m unittest discover tests
```
All tests should report `OK`.

## 7. Common Installation Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: No module named 'bcrypt'` | Dependency not installed | Run `pip install -r requirements.txt` |
| `ModuleNotFoundError: No module named 'tkinter'` | Tkinter not installed (Linux) | `sudo apt-get install python3-tk` |
| `sqlite3.OperationalError: database is locked` | Two instances running at once | Close other running copies of the app |
| GUI looks tiny/huge | OS display scaling | Adjust your OS display scaling settings; the app uses fixed pixel sizes |

## 8. Resetting the Database
To start fresh (wipe all data), simply delete:
```
database/parking_system.db
```
and relaunch `main.py` — it will be recreated automatically with
default slots and the default admin account.
