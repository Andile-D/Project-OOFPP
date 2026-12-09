"""
Stores and updates habits
"""

from datetime import date


class Habits:
    def __init__(self, category, habit, frequency="daily"):
        self.check = False
        self.category = category
        self.habit = habit
        self.frequency = frequency
        self.completed_dates = []

    def complete(self, completed_date=None):
        if completed_date is None:
            completed_date = date.today().isoformat()

        try:
            date.fromisoformat(completed_date)
        except ValueError:
            return False

        # Do not record the same habit twice on one date
        if completed_date not in self.completed_dates:
            self.completed_dates.append(completed_date)

        self.check = True
        return True


habit_list = {}


def add_habit(category, habit, frequency="daily"):
    habit = habit.strip()
    frequency = frequency.lower()

    if not habit:
        return False

    if habit in habit_list:
        return False

    if frequency not in ("daily", "weekly"):
        return False

    habit_list[habit] = Habits(category, habit, frequency)
    return True


def get_habit(habit_name):
    return habit_list.get(habit_name)


def remove_habit(habit_name):
    if habit_name in habit_list:
        del habit_list[habit_name]
        return True

    return False


def check_habit(habit_name, completed_date=None):
    habit = get_habit(habit_name)

    if habit is None:
        return False

    return habit.complete(completed_date)
