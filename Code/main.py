from datetime import date
import matplotlib.pyplot as plot


class Habits:
    def __init__(self, category, habit, frequency="daily"):
        self.category = category
        self.habit = habit
        self.frequency = frequency
        self.check = False
        self.completed_dates = []

    def complete(self, completed_date=None):
        self.check = True
        self.completed_dates.append(completed_date or date.today().isoformat())


habit_list = {}


def add_habit():
    category = input("Category: ")
    habit = input("Habit: ")
    frequency = input("Enter 'daily' or 'weekly': ").lower()

    if frequency not in ("daily", "weekly"):
        print("Error, enter 'daily' or 'weekly'.")
        return

    habit_list[habit] = Habits(category, habit, frequency)
    print("Habit successfully added!")


def edit_habit():
    habit_name = input("Enter the habit name: ")

    if habit_name not in habit_list:
        print("Habit not found.")
        return

    habit = habit_list[habit_name]
    habit.category = input("New category: ") or habit.category
    new_frequency = input("New frequency (daily/weekly): ").lower()

    if new_frequency:
        if new_frequency not in ("daily", "weekly"):
            print("Invalid frequency.")
            return
        habit.frequency = new_frequency

    print("Your habit has been updated!")


def remove_habit():
    habit_name = input("Enter the habit name: ")

    if habit_name in habit_list:
        habit_list.pop(habit_name)
        print("Habit succesfully deleted!")
    else:
        print("Habit not found.")


def check_habit():
    habit_name = input("Enter the habit name: ")

    if habit_name not in habit_list:
        print("Habit not found.")
        return

    completed_date = input("Date (YYYY-MM-DD, leave blank for today): ")
    habit_list[habit_name].complete(completed_date or None)
    print("Habit checked off!")


def review_habits():
    if not habit_list:
        print("No habits have been created.")
        return

    print("Habit progress:")
    for name, habit in habit_list.items():
        print(name + ": " + str(len(habit.completed_dates)) + " completions")

    print("1. Daily graph")
    print("2. Weekly graph")
    print("3. Both")
    choice = input("Choose: ")

    if choice in ("1", "3"):
        graph_habits("daily")
    if choice in ("2", "3"):
        graph_habits("weekly")


def graph_habits(frequency):
    names = []
    values = []

    for name, habit in habit_list.items():
        if habit.frequency == frequency:
            names.append(name)
            values.append(len(habit.completed_dates))

    if not names:
        print("No " + frequency + " habits to display.")
        return

    colour = "orange" if frequency == "daily" else "green"
    plot.figure(figsize=(8, 4))
    plot.barh(names, values, color=colour)
    plot.xlabel("Completed periods")
    plot.ylabel("Habit")
    plot.title(frequency.title() + " habit progress")
    plot.tight_layout()
    plot.show()


def main():
    while True:
        print("\nMenu Options")
        print("1. Create habit")
        print("2. Edit habit")
        print("3. Delete habit")
        print("4. Check off your habit")
        print("5. Review your progress")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_habit()
        elif choice == "2":
            edit_habit()
        elif choice == "3":
            remove_habit()
        elif choice == "4":
            check_habit()
        elif choice == "5":
            review_habits()
        elif choice == "6":
            print("See you next time!")
            break
        else:
            print("Error try valid option")


if __name__ == "__main__":
    main()
