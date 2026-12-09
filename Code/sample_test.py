"""
Tests for habit operations
"""

import unittest
from datetime import date
from prototype import habit_list, add_habit, get_habit, remove_habit, check_habit


class HabitTests(unittest.TestCase):
    def setUp(self):
        habit_list.clear()

    def test_add_habit(self):
        self.assertTrue(add_habit("Health", "Walk", "daily"))
        self.assertIsNotNone(get_habit("Walk"))

    def test_duplicate_habit(self):
        add_habit("Health", "Walk", "daily")
        self.assertFalse(add_habit("Health", "Walk", "daily"))

    def test_invalid_frequency(self):
        self.assertFalse(add_habit("Health", "Walk", "monthly"))

    def test_check_habit(self):
        add_habit("Health", "Walk", "daily")
        self.assertTrue(check_habit("Walk", "2026-12-09"))

        habit = get_habit("Walk")
        self.assertEqual(habit.completed_dates.count("2026-12-09"), 1)

    def test_duplicate_date(self):
        add_habit("Health", "Walk", "daily")
        check_habit("Walk", "2026-12-09")
        check_habit("Walk", "2026-12-09")

        habit = get_habit("Walk")
        self.assertEqual(len(habit.completed_dates), 1)

    def test_invalid_date(self):
        add_habit("Health", "Walk", "daily")
        self.assertFalse(check_habit("Walk", "not-a-date"))

    def test_remove_habit(self):
        add_habit("Health", "Walk", "daily")
        self.assertTrue(remove_habit("Walk"))
        self.assertIsNone(get_habit("Walk"))

    def test_today(self):
        add_habit("Health", "Walk", "daily")
        self.assertTrue(check_habit("Walk"))

        habit = get_habit("Walk")
        self.assertIn(date.today().isoformat(), habit.completed_dates)


if __name__ == "__main__":
    unittest.main()
