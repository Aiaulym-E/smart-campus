import unittest
from datetime import datetime

from smart_campus.checker import check_availability

NOW = datetime(2030, 1, 1, 9, 0)
START = datetime(2030, 1, 10, 8, 0)


class TestDurationMessage(unittest.TestCase):
    def test_121_minutes_message(self):
        r = check_availability("A-101", START, 121, NOW)
        self.assertFalse(r.available)
        self.assertIn("between 1 and 120 minutes", r.message)
        self.assertIn("121", r.message)

    def test_120_minutes_still_available(self):
        self.assertTrue(check_availability("A-101", START, 120, NOW).available)


if __name__ == "__main__":
    unittest.main()
