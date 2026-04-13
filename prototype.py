
#getting players check item                 #name ~ category, desc ~ habit, item ~ task, check_list ~ habits_list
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
    
#remove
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
def review():
   
import matplotlib.pyplot as plot
import sample

# Weekly graph
time_span = list("One", "Two", "Three", "Four") # this is the week key
sample_values = list_1() # these are the gathered corresponding data
habit_1 = weekly_habit
height = 0.2
colour = 'green'

plot.barh(sample_values, time_span, height = height, colour = colour)

plot.xlabel(habit_1)
plot.ylabel('Week')
plot.title('This is your progress')

plot.show()


# Daily graph
import matplotlib.pyplot as plot
import sample

time_span = list("One", "Two", "Three", "Four", "Five", "Six", "Seven") # this is the daily key
sample_values = list_2() # must be 'daily' the gathered corresponding data
habit_2 = daily_habit
height = 0.2
colour = 'orange'

plot.barh(sample_values, time_span, height = height, colour = colour)

plot.xlabel(habit_2) #habit needs to be specific to daily and weekly so not everything is pulled
plot.ylabel('Daily')
plot.title('This is your progress')

plot.show()


# Link/plot results to the graph some how.
def habit_list():
    if habits_list == []:
        return None
    print("choose a task:")
  user_input = input("")
  for task in habits_list:
      print(f"{task.category}")
  user_input = input("which task?")
  for task in habits_list:
      if user_input == task.category:
          return task
      get_task()


"""
Sign up/ Login (Moved to the bottom)
"""

# Pick or customize category
def category():
    categories = ["Self-care", "Health", "Educational", "Social", "Recreational"]
    print("Choose a default category or Create your own: ")

print(categories)
user_category = input()
    if user_category != categories 
    habits_list.append(Check (input())
           

# List all habits
def habit():
     habits = ["Drink 2L of water", "Read 2 pages", "Make someone smile", "Learn something new", "20min walk"]
     print("Choose a habit or Create your own: ")

print(habits)
user_habit = input()
    if user_habit != habits
    habits_list.append(Check (input())

                      
# Select Frequency
def frequency():
    print("Choose your frequency: Enter 'Weekly' for weekly or 'Daily' for daily")
    
user_frequency = input()
habits_list.append(Check (input())
weekly = habit_1 = weekly_habit
daily = habit_2 = daily_habit
                  
# Choose time
def hour():  # Does this need to be a function?
    print("Choose your time: 'Note' if 9am enter 9 if 9pm enter 21, enter just the number")

user_time = int(input())
habits_list.append(Check (input())

"""
Combine category and habits under 'add' unify the results
"""
# Data combined 
def add():
    category = input("category: ")
    habit = input("habit: ")
    frequency = input("frequency: ")
    hour = input("hour: ")
habits_list.append(Check(category, habit))

# habit list
def habit_list():
    print(habits_list)

#remove
def remove():
    task = get_task()
    habits_list.remove(task)

# Check-off habit
def check():
    task = get_task()
    task.check = True

# Reward

def reward():          # see if this needs to be a function
    import random
    reward_voucher = ["Store A":"385682931", "Store B":"256789101", "Store C": "108910256"]
    print(random.choice(reward_voucher)
    print("Congratulations! you completed your streak " + reward_voucher) 
   
while reward_voucher == 0:
    daily_streak = 28, weekly_streak = 4
    if daily_streak = 28 and weekly_streak = 4:
        rewards(reward_voucher)
        break
    else:
    print("You broke your streak, you'll do better next time.")
    habits_list.append(Check(category, habit))

# streak = user_max_streak input() # here check the streaks do a less than function 

"""
This is the menu
"""

def menu():
    print("Login or Signup? Enter 'login' for Login and 'signup' for Signup.")
    user_option = input()
    if user_option == "login":
          print("Enter username")
              option = input()

    elif user_option == "signup":
        print("Enter username")
        user = input() 

user == option  # stores user information 
my_user = [user]

# Menu page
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
