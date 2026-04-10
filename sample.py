
#getting players check item                 #name ~ category, desc ~ habit, item ~ task, check_list ~ habit_list
def get_item():
    if habit_list == []:
        return None
    print("choose an item:")
  user_input = input("")
  for item in habit_list:
      print(f"{item.name}")
  user_input = input("which item?")
  for item in habit_list:
      if user_input == item.name:
          return item
      get_item()

#add
def add():
    name = input("name: ")
    desc = input("desc: ")
    habit_list.append(Check(name, desc))
    
#remove (change 'remove' name to 'delete'
def remove():
    item = get_item()
    habit_list.remove(item)

#check
def check():
    item = get_item()
    item.check = True

"""
The function below runs through all the above functions

"""

def main():
    print("This is the checklist!")
    print("What command:")
    print("add, remove, check")
    i = input() 

    if i == "add":
        add()
    elif i == "remove":
        remove()
    elif i == "check":
        check()
-------------------------------------------------
# Stores the habits, will make the list

class Habits:
    def __init__(self, category, habit):
        self.check = False
        self.category = category
        self.habit = habit
      
        def edit(self, habit):
            self.habit = habit
      
habit_list = []

# Analyse (getting users check task)
def get_task():
    if habit_list == []:
        return None
    print("choose a task:")
  user_input = input("")
  for item in habit_list:
      print(f"{task.category}")
  user_input = input("which task?")
  for task in habit_list:
      if user_input == task.category:
          return task
      get_task()

# Step 1: Sign up/ Login (Moved to the bottom)

print("Login or Signup? Enter 'login' for Login and 'signup' for Signup.")
user_option = input()
if user_option == "login":
  print("Enter username")
else:
  user_option == "signup";
  print("Enter email address")
print("Error") # Fix more of this error stuff get it refined, to print only when it should


# Step 2:  Pick or customize category (Adjust code to be neater)
# Note default categories

def category():
    categories = ["Self-care", "Health", "Educational", "Social", "Recreational"] # Show printed defaults
    print("Choose a default category or Create your own:") 
    user_category = input()
    if user_category != categories 
    habit_list.append(Check (input())
           

# Step 3: List all habits
def habit():
     habits = ["Drink 2L of water", "Read 2 pages", "Make someone smile", "Learn something new", "20min walk"]
     print("Choose a habit: ")
     user_habit = input()
    if user_habit != habits
    habit_list.append(Check (input())
# user_habit = hab_1 (store the input in x)

# Step 4: Select Frequency
def frequency():
    frequencies = ["Weekly", "Daily"]
    print("Choose your frequency: Enter 'Weekly' for weekly or 'Daily' for daily")
    user_frequency = input()
    habit_list.append(Check (input())
# user_frequency = f_1 (store the input in x)

# Step 5: Choose time
def hour():
    user_time = int(input())
    # see if you need to have a print statement here
print("Choose your time: 'Note' if 9am enter 9 if 9pm enter 21, enter just the number")
# user_time = t_1 (store the input in x)

# Step 6: Check-off habit

def check():
    task = get_task()
    task.check = True


# Step 7: Analyse



# Step 8: Reward (add meat to code)
def reward():
    name = my_user(0)
    streak = user_max_streak input() # here check the streaks do a less than function 
    check_list.append(Check(name, desc)) #rather import the rewards as a file for neater code

"""
This is the menu
"""

def menu():
    print("Login or Signup? Enter 'login' for Login and 'signup' for Signup.")
    user_option = input()
    if user_option == "login":
          print("Enter username")
              option = input()
    else:
      user_option == "signup";
    print("Enter email address")
        user = input()
print("You're in") 

# stores user information 
user == option
my_user = [option, user]

print("Menu:")
print("add, remove, check, habit list, review, reward")
    action = input() 
    if action == "add":
        add()
    elif action == "remove":
        remove()
    elif action == "check":
        check()
    elif action == "habit_list"
        habit_list()
    elif action == "review"
        review()
    elif action == "reward"
        reward()
