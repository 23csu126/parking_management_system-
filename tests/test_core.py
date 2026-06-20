"""
tests/test_core.py
--------------------
Unit tests for the non-GUI business logic. Run with:
    python -m unittest discover tests

These tests use a temporary SQLite file so they never touch your real
parking_system.db data.
"""

import os
import sys
import tempfile
import unittest

# Make the project root importable when running tests from the tests/ folder
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config

# Redirect the database to a temporary file BEFORE importing database.py,
# so the singleton `db` instance is created against the test database.
TEST_DB_FD, TEST_DB_PATH = tempfile.mkstemp(suffix=".db")
config.DB_PATH = TEST_DB_PATH

from database import Database  # noqa: E402
import database as database_module  # noqa: E402
database_module.db = Database(TEST_DB_PATH)

from auth import AuthManager  # noqa: E402
from parking_manager import ParkingManager  # noqa: E402
from payment_manager import PaymentManager  # noqa: E402
from utils import validate_vehicle_number, validate_phone  # noqa: E402


class TestUtils(unittest.TestCase):
    def test_valid_vehicle_numbers(self):
        self.assertTrue(validate_vehicle_number("MH12AB1234"))
        self.assertTrue(validate_vehicle_number("DL 8C A 1234"))

    def test_invalid_vehicle_numbers(self):
        self.assertFalse(validate_vehicle_number("12345"))
        self.assertFalse(validate_vehicle_number(""))

    def test_phone_validation(self):
        self.assertTrue(validate_phone("9876543210"))
        self.assertFalse(validate_phone("12345"))
        self.assertTrue(validate_phone(""))  # optional field


class TestAuthManager(unittest.TestCase):
    def setUp(self):
        self.auth = AuthManager()

    def test_register_and_login(self):
        success, _ = self.auth.register("testuser1", "password123", "Test User")
        self.assertTrue(success)
        user, message = self.auth.login("testuser1", "password123")
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "testuser1")

    def test_login_wrong_password(self):
        self.auth.register("testuser2", "password123", "Test User 2")
        user, message = self.auth.login("testuser2", "wrongpass")
        self.assertIsNone(user)

    def test_duplicate_registration_fails(self):
        self.auth.register("dupeuser", "password123", "Dupe")
        success, message = self.auth.register("dupeuser", "password456", "Dupe Again")
        self.assertFalse(success)


class TestParkingManager(unittest.TestCase):
    def setUp(self):
        self.pm = ParkingManager()

    def test_vehicle_entry_and_exit_cycle(self):
        success, message, entry_id = self.pm.vehicle_entry("KA01AB9999", "4-Wheeler", "Alice", "9876543210")
        self.assertTrue(success)
        self.assertIsNotNone(entry_id)

        active = self.pm.get_active_entry_by_number("KA01AB9999")
        self.assertIsNotNone(active)
        self.assertEqual(active.status, "PARKED")

        success2, message2 = self.pm.process_exit(entry_id, 50.0)
        self.assertTrue(success2)

        active_after = self.pm.get_active_entry_by_number("KA01AB9999")
        self.assertIsNone(active_after)

    def test_duplicate_entry_blocked(self):
        self.pm.vehicle_entry("KA02CD8888", "2-Wheeler", "Bob", "")
        success, message, entry_id = self.pm.vehicle_entry("KA02CD8888", "2-Wheeler", "Bob", "")
        self.assertFalse(success)


class TestPaymentManager(unittest.TestCase):
    def setUp(self):
        self.pay = PaymentManager()

    def test_fee_calculation_first_hour(self):
        from utils import now_str
        result = self.pay.calculate_fee("4-Wheeler", now_str())
        self.assertEqual(result["amount"], 20)  # first hour rate

    def test_minimum_fee_applies(self):
        result = self.pay.calculate_fee("2-Wheeler", "2026-01-01 10:00:00",
                                         exit_time=__import__("datetime").datetime(2026, 1, 1, 10, 0, 5))
        self.assertGreaterEqual(result["amount"], config.MINIMUM_FEE)


if __name__ == "__main__":
    unittest.main()
