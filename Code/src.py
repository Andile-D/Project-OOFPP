"""
This is the welcome screen
"""

class Habits:
    def __init__(self, name, periodicity):
        self.name = name
        self.periodicity = periodicity
        self.completed_dates = []

    def complete(self, date):
        self.completed_dates.append(date)


print("Login or Signup? Enter 'login' for Login and 'signup' for Signup.")
user_option = input()

if user_option == "login":
    print("Enter username")
    user_info = input()
elif user_option == "signup":
    print("Enter email address")
    user_info = input()
else:
    print("Error: enter login or signup.")
    user_info = ""

user = user_info
print("Welcome " + user)
print("Let's begin!...")

walk = Habits("Walk", "daily")
make_someone_smile = Habits("Make someone smile", "weekly")

walk.completed_dates.append("Monday")
make_someone_smile.completed_dates.append("2026-04-13")

print(walk.completed_dates)
print(make_someone_smile.completed_dates)

"""
Create habit
"""

class Habits:
    def __init__(self.name, periodicity):
       self.name = name
       self.periodicity = [daily, weekly]
       self.completed_date = []

    def complete(self,date):
       self.periodicity.append(date)

walk = Habit("Walk", "daily")
make_someone_smile = Habit("make someone smile", "weekly")
new_habit = Habit.append()

"""
Select Category
"""
health = category("health")
social = category("social")

class category:
    def__init__(self.title, new_category)
    new_category = category.append() 

category = category("health", "social")

"""
Track frequency
"""
def category(title, new_category):
    new_category = category.append()

walk.completed_dates.append("Monday")
make_someone_smile.completed_dates.append("2026-04-13")

print(walk.completed_dates)
print(make_someone_smile.completed_dates)
