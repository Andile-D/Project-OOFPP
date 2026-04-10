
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

# print all the data stored in x from above here.
"""
# These are the defaults.
#task_1 = {"Category": "Self-care", "Colour":"Red", "Habit":"Drink 2L of water", "Frequency":"Daily"}
#task_2 = {"Category": "Social", "Colour":"Yellow", "Habit":"Make someone smile", "Frequency":"Daily"}
#task_3 = {"Category": "Educational", "Colour":"Purple", "Habit":"Learn something new", "Frequency":"Weekly"}
#task_4 = {"Category": "Health", "Colour":"Pink", "Habit":"20min walk", "Frequency":"Weekly"}
#task_5 = {"Category": "Recreational", "Colour":"Blue", "Habit":"Read 2 pages", "Frequency":"Daily"}

#habits = [task_1, task_2, task_3, task_4, task_5]
#print(habits)
"""
# Option 2
def check():
    task = get_task()
    task.check = True

# Option 1
task_1 = {"Category": cat_1, "Habit": hab_1, "Frequency": f_1, "Time": t_1}

# 'Drink 2L of water sample data' / task_1
# method that will use input data
print("Week one progress:")
week_one = int (input())
if int(week_one) < 7:
  print("That's all we're done")
  print(week_one)
print("That's a week down!")

print("Week two progress:")
week_two = int (input())
if int(week_two) < 7:
  print("That's all we're done")
  print(week_two)
print("That's another week down!")

print("Week three progress:")
week_three = int (input())
if int(week_three) < 7:
  print("That's all we're done")
  print(week_three)
print("Almost there!")

print("Week four progress:")
week_four = int (input())
if int(week_four) < 7:
  print("That's all we're done")
  print(week_four)
print("We're done!")

days = [week_one, week_two, week_three, week_four]
frequency = iter(days)
print(next(days))
print(next(days))
print(next(days))
print(next(days))

water_streak = [for n in days if n < 7]
print("This is the longest streak here " + water_streak)

# 'Make someone smile'/ task_2

print("Week one progress:")
w_one = int (input())
if int(w_one) < 7:
  print("That's all we're done")
  print(w_one)
print("That's a week down!")

print("Week two progress:")
w_two = int (input())
if int(w_two) < 7:
  print("That's all we're done")
  print(w_two)
print("That's another week down!")

print("Week three progress:")
w_three = int (input())
if int(w_three) < 7:
  print("That's all we're done")
  print(w_three)
print("Almost there!")

print("Week four progress:")
w_four = int (input())
if int(w_four) < 7:
  print("That's all we're done")
  print(w_four)
print("We're done!")

day = [w_one, w_two, w_three, w_four]
frequencys = iter(day)
print(next(day))
print(next(day))
print(next(day))
print(next(day))

smile_streak = [for n in day if n < 7]
print("This is the longest streak here " + smile_streak)

#compare streaks iterators
for progress in days:
  if progress < 7:
    print(progress)

print("longest water streak") 

for progres in day:
  if progres < 7:
    print(progres)

print("longest smile streak")

max_streak = 28 #the largest a streak can be for over 4 weeks
while True:
  user_max_streak = int(input("Whats your longest streak?"))
if user_max_streak <= max_streak:
    print("This is the longest streak overall")
    break
else:
  print("You broke your streak!")
print("You'll do better next time")
#have a code name for the users max max streak

# Step 7: Analyse

Using sample data of habit, 'Make someone smile'/ task_4
# week_one = 5
# week_two = 5
# week_three = 6
# week_four = 7

import matplotlib.pyplot as plot
import sample

time_span = list("One", "Two", "Three", "Four") # this is the key/the week
sample_values = list(5,5,6,7) # these are the gathered corresponding data
height = 0.2
colour = 'yellow'

plot.barh(sample_values, time_span, height = height, colour = colour)

plot.xlabel('Number of people')
plot.ylabel('Week')
plot.title('Making someone smile')

plot.show()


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
