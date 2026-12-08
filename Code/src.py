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
walk.completed_dates.append("Monday")
make_someone_smile.completed_dates.append("2026-04-13")
   
print(walk.completed_dates)
print(make_someone_smile.completed_dates)


"""
Puts in the habits and starts the 'check' function not just listing it
"""

class Habits:
    def __init__(self, category: str, habit: str, desc: str):
        self.check = False
        self.category = category
        self.habit = habit
        self.desc = desc

    def edit(self, desc):
        self.desc = desc
        print(f"new desc: {self.desc}") # see if you can't add 'habit' to be edited here too

check_list = []

#analysis (tracks habits)
def track():
    for i in check_list:
        print(i.category)
        print(i.habit)
        if i.complete == True:
            print("done")
        if i.complete == False:
            print("incomplete")

#code for storing the users complete/incomplete habits

#code for rewards for the complete items
import rewards, random

reward = random.choice(rewards.voucher_list)

print(f"Congratulations!!! redeem your voucher now {reward}")

#getting users habit(item)
def get_item():
    if check_list == []:
        return None
    print("choose an item:")
user_input = input("")
for item in check_list:
    print(f"{item.category}")
user_input = input("which item?")
for item in check_list:
      if user_input == item.category:
          item
get_item()


#add
def add():
    category = input("category: ")
    habit = input("habit: ")
    desc = input("desc: ")
    check_list.append(Check(category, habit, desc))

#delete
def delete():
    item = get_item()
    check_list.delete(item)

#complete
def complete():
    item = get_item()
    item.complete = True

def edit():
    item = get_item()
    inp = input("new desc:")
    item.edit(inp)

#menu
def menu():
    print("This should be the menu") # possibly list other 'print' words below for the different menu options, each print with a different name then putting an input function, for the user to pick from those listed options

"""
The function below runs through all the above functions

"""

def main():
    print("Creating a habit!")
    print("Edit your habit:")
    print("add, delete, complete")
    i = input()

    if i == "add":
        add()
    elif i == "delete":
        delete()
    elif i == "complete":
        complete()
    elif i == "track":
        track()
    else:
        menu()

    main()

main()

"""
The messages section
"""
# fill in your code here
