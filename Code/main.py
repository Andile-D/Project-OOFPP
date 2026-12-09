"""
Habit Tracker
"""

from prototype import habit_list, add_habit, get_habit, remove_habit, check_habit
from Analysis import print_progress


def main():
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
                print("Habit successfully added!")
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

                print("Your habit has been updated!")

        elif choice == "3":
            habit_name = input("Enter the habit name: ")

            if remove_habit(habit_name):
                print("Habit successfully deleted!")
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
                print("Habit checked off!")
            else:
                print("Habit not found.")

        elif choice == "5":
            habit_name = input("Enter the habit name: ")
            habit = get_habit(habit_name)

            if habit is None:
                print("Habit not found.")
            else:
                print_progress(habit)

        elif choice == "6":
            print("See you next time!")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
