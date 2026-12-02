import unittest
from datetime import datetime

from smart_campus.checker import BOOKINGS, check_availability

NOW = datetime(2030, 1, 1, 9, 0)
DAY = lambda h, m=0: datetime(2030, 1, 10, h, m)


class TestChecker(unittest.TestCase):
    def test_start_in_past(self):
        self.assertFalse(check_availability("A-101", datetime(2029, 1, 1), 30, NOW).available)

    def test_duration_0_invalid(self):
        self.assertFalse(check_availability("A-101", DAY(8), 0, NOW).available)

    def test_duration_120_valid(self):
        self.assertTrue(check_availability("A-101", DAY(8), 120, NOW).available)

    def test_duration_121_invalid(self):
        self.assertFalse(check_availability("A-101", DAY(8), 121, NOW).available)

    def test_overlap_unavailable(self):
        self.assertFalse(check_availability("A-101", DAY(10, 30), 30, NOW).available)

    def test_blocked_room_unavailable(self):
        self.assertFalse(check_availability("B-204", DAY(8), 30, NOW).available)

    def test_adjacent_after_ok(self):
        self.assertTrue(check_availability("A-101", DAY(11), 60, NOW).available)

    def test_adjacent_before_ok(self):
        self.assertTrue(check_availability("A-101", DAY(9), 60, NOW).available)

    def test_bookings_unchanged(self):
        before = list(BOOKINGS)
        check_availability("A-101", DAY(10, 30), 30, NOW)
        check_availability("A-101", DAY(8), 121, NOW)
        self.assertEqual(before, list(BOOKINGS))


if __name__ == "__main__":
    unittest.main()
