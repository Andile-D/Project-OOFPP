"""
Habit Tracker
"""

import json
from pathlib import Path
from prototype import habit_list, Habits, add_habit, get_habit, remove_habit, check_habit
from Analysis import print_progress

DATA_FILE = Path("habits.json")


def save_habits():
    data = {}

    for name, habit in habit_list.items():
        data[name] = {
            "category": habit.category,
            "frequency": habit.frequency,
            "completed_dates": habit.completed_dates
        }

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_habits():
    if not DATA_FILE.exists():
        return

    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    for name, values in data.items():
        habit = Habits(
            values["category"],
            name,
            values["frequency"]
        )
        habit.completed_dates = values["completed_dates"]
        habit.check = len(habit.completed_dates) > 0
        habit_list[name] = habit


def main():
    load_habits()

    while True:
        print("\nHabit Tracker")
        print("1. Create habit")
        print("2. Edit habit")
        print("3. Delete habit")
        print("4. Check off habit")
        print("5. Review progress")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            category = input("Category: ")
            habit = input("Habit: ")
            frequency = input("Daily or weekly: ").lower()

            if add_habit(category, habit, frequency):
                save_habits()
                print("Habit added!")
            else:
                print("Habit could not be added.")

        elif choice == "2":
            habit_name = input("Enter the habit name: ")
            habit = get_habit(habit_name)

            if habit is None:
                print("Habit not found.")
            else:
                category = input("New category: ")
                frequency = input("New frequency: ").lower()

                if category:
                    habit.category = category
                if frequency in ("daily", "weekly"):
                    habit.frequency = frequency
                elif frequency:
                    print("Invalid frequency.")

                save_habits()
                print("Habit edited!")

        elif choice == "3":
            habit_name = input("Enter the habit name: ")

            if remove_habit(habit_name):
                save_habits()
                print("Habit deleted!")
            else:
                print("Habit not found.")

        elif choice == "4":
            habit_name = input("Enter the habit name: ")
            completed_date = input(
                "Date (YYYY-MM-DD, leave blank for today): "
            )

            if not completed_date:
                completed_date = None

            if check_habit(habit_name, completed_date):
                save_habits()
                print("Habit checked off!")
            else:
                print("Habit not found or date is invalid.")

        elif choice == "5":
            habit_name = input("Enter the habit name: ")
            habit = get_habit(habit_name)

            if habit is None:
                print("Habit not found.")
            else:
                print_progress(habit)

        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
