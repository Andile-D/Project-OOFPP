"""
Analyses habit progress
"""

from datetime import date, timedelta


def daily_progress(habit, today=None):
    if today is None:
        today = date.today()

    completed_dates = set(habit.completed_dates)
    progress = []

    # show completions for the last seven days
    for days_ago in range(6, -1, -1):
        this_day = today - timedelta(days=days_ago)
        completed = this_day.isoformat() in completed_dates
        progress.append((this_day.isoformat(), completed))

    return progress


def weekly_progress(habit, today=None):
    if today is None:
        today = date.today()

    completed_dates = set(habit.completed_dates)
    progress = []

    # count completions over the last four weeks
    for weeks_ago in range(3, -1, -1):
        end_day = today - timedelta(days=weeks_ago * 7)
        start_day = end_day - timedelta(days=6)

        count = 0
        for completed_date in completed_dates:
            try:
                completed_day = date.fromisoformat(completed_date)
            except ValueError:
                continue

            if start_day <= completed_day <= end_day:
                count += 1

        progress.append((start_day, end_day, count))

    return progress


def print_progress(habit):
    print("Habit:", habit.habit)
    print("Frequency:", habit.frequency)
    print("Total completions:", len(set(habit.completed_dates)))

    if habit.frequency == "daily":
        for completed_day, completed in daily_progress(habit):
            if completed:
                print(completed_day, "completed")
            else:
                print(completed_day, "not completed")
    else:
        for start_day, end_day, count in weekly_progress(habit):
            print(start_day, "to", end_day, ":", count, "completions")
