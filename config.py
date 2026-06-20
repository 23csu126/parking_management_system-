"""
config.py
---------
Central configuration file for the Parking Management System.
Keeping all constants in ONE place means changing a rate, a slot count,
or the database path does not require touching multiple files.
This follows the "Single Source of Truth" principle of clean code.
"""

import os

# ---------------------------------------------------------------------
# Base paths
# ---------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "parking_system.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "database.sql")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Make sure required folders exist at import time
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# ---------------------------------------------------------------------
# Application metadata
# ---------------------------------------------------------------------
APP_NAME = "Smart Parking Management System"
APP_VERSION = "1.0.0"
ORGANIZATION = "Your College / Company Name"

# ---------------------------------------------------------------------
# Parking facility configuration
# ---------------------------------------------------------------------
# Number of slots to auto-create per vehicle type on first run.
SLOT_CONFIG = {
    "2-Wheeler": 20,
    "4-Wheeler": 15,
    "Heavy": 5,
}

VEHICLE_TYPES = list(SLOT_CONFIG.keys())

# ---------------------------------------------------------------------
# Fee structure (₹ per hour, first hour flat, then per-hour slabs)
# FIRST_HOUR_RATE: charged for the first hour (or part of it)
# ADDITIONAL_HOUR_RATE: charged for every hour after the first
# ---------------------------------------------------------------------
FEE_STRUCTURE = {
    "2-Wheeler": {"first_hour": 10, "additional_hour": 5},
    "4-Wheeler": {"first_hour": 20, "additional_hour": 10},
    "Heavy":     {"first_hour": 50, "additional_hour": 25},
}

# Minimum fee charged for any vehicle, regardless of duration
MINIMUM_FEE = 10

# ---------------------------------------------------------------------
# Security
# ---------------------------------------------------------------------
# bcrypt cost factor - higher is slower but more secure. 12 is a good
# balance for a desktop application.
BCRYPT_ROUNDS = 12

# ---------------------------------------------------------------------
# GUI Settings
# ---------------------------------------------------------------------
WINDOW_BG = "#1e293b"
PRIMARY_COLOR = "#2563eb"
SUCCESS_COLOR = "#16a34a"
DANGER_COLOR = "#dc2626"
FONT_FAMILY = "Segoe UI"
