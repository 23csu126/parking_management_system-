-- =====================================================================
-- Parking Management System - Database Schema
-- Database Engine : SQLite 3
-- =====================================================================
-- This script creates all tables required by the system.
-- It is executed automatically by database.py on first run, but can
-- also be run manually using: sqlite3 parking_system.db < database.sql
-- =====================================================================

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------
-- Table: users
-- Stores login credentials for Admin / Operator accounts.
-- Passwords are NEVER stored in plain text - only bcrypt hashes.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    user_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    username       TEXT NOT NULL UNIQUE,
    password_hash  TEXT NOT NULL,
    full_name      TEXT NOT NULL,
    role           TEXT NOT NULL CHECK(role IN ('admin', 'operator')) DEFAULT 'operator',
    created_at     TEXT NOT NULL DEFAULT (datetime('now')),
    is_active      INTEGER NOT NULL DEFAULT 1
);

-- ---------------------------------------------------------------------
-- Table: parking_slots
-- Represents every physical parking slot in the facility.
-- status: 'FREE' or 'OCCUPIED'
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS parking_slots (
    slot_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    slot_number    TEXT NOT NULL UNIQUE,
    floor          INTEGER NOT NULL DEFAULT 1,
    vehicle_type   TEXT NOT NULL CHECK(vehicle_type IN ('2-Wheeler', '4-Wheeler', 'Heavy')),
    status         TEXT NOT NULL CHECK(status IN ('FREE', 'OCCUPIED')) DEFAULT 'FREE'
);

-- ---------------------------------------------------------------------
-- Table: vehicle_entries
-- One row per visit (entry -> exit). status: 'PARKED' or 'EXITED'
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS vehicle_entries (
    entry_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    vehicle_number  TEXT NOT NULL,
    vehicle_type    TEXT NOT NULL CHECK(vehicle_type IN ('2-Wheeler', '4-Wheeler', 'Heavy')),
    owner_name      TEXT,
    phone_number    TEXT,
    slot_id         INTEGER NOT NULL,
    entry_time      TEXT NOT NULL DEFAULT (datetime('now')),
    exit_time       TEXT,
    fee_amount      REAL DEFAULT 0,
    payment_status  TEXT NOT NULL CHECK(payment_status IN ('PENDING', 'PAID')) DEFAULT 'PENDING',
    status          TEXT NOT NULL CHECK(status IN ('PARKED', 'EXITED')) DEFAULT 'PARKED',
    created_by      INTEGER,
    FOREIGN KEY (slot_id) REFERENCES parking_slots(slot_id),
    FOREIGN KEY (created_by) REFERENCES users(user_id)
);

-- ---------------------------------------------------------------------
-- Table: payments
-- Stores receipt/payment records, linked 1-1 with a vehicle_entries row.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS payments (
    payment_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    entry_id        INTEGER NOT NULL,
    receipt_number  TEXT NOT NULL UNIQUE,
    amount          REAL NOT NULL,
    payment_method  TEXT NOT NULL CHECK(payment_method IN ('Cash', 'Card', 'UPI')) DEFAULT 'Cash',
    payment_time    TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (entry_id) REFERENCES vehicle_entries(entry_id)
);

-- ---------------------------------------------------------------------
-- Helpful indexes for faster search/reporting
-- ---------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_vehicle_number ON vehicle_entries(vehicle_number);
CREATE INDEX IF NOT EXISTS idx_entry_status ON vehicle_entries(status);
CREATE INDEX IF NOT EXISTS idx_slot_status ON parking_slots(status);
