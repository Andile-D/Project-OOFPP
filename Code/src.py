"""
This is the welcome screen
"""

print("Login or Signup? Enter 'login' for Login and 'signup' for Signup.")
user_option = input()
if user_option == "login":
    print("Enter username")
    user_info = input()
elif user_option == "signup":
    print("Enter email address")
    user_info = input()
else:
    print("Error,Enter 'login' for Login and 'signup' for Signup. Only lowercase, no numbers or characters.")
    user_option = input()

user_option = "login","signup"
user = user_info
while False:
    user_option = input()
if user_option == user_option:
   print("Welcome " + user)
else:
    print("Enter valid option")
    user_info = input()
try: user_info = "User"
finally: print("Let's begin!...")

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
