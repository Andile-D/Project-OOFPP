"""
Welcome screen, 

Login or Signup

""" 

print("Login or Signup? Enter 'login' for Login and 'signup' for Signup.")
user_option = input()
if user_option == "login":
  print("Enter username")
else:
  user_option == "signup";
  print("Enter email address")
print("Error") # Fix more of this error stuff get it refined, to print only when it should

"""
Pick or customize category

Below are the dafault colours with the default categories.
"""


task_1 = {"Category": "Self-care", "Colour":"Red", "Habit":"Drink 2L of water", "Frequency":"Daily"}
task_2 = {"Category": "Health", "Colour":"Pink", "Habit":"20min walk", "Frequency":"Weekly"} 
task_3 = {"Category": "Educational", "Colour":"Purple", "Habit":"Learn something new", "Frequency":"Weekly"}
task_4 = {"Category": "Social", "Colour":"Yellow", "Habit":"Make someone smile", "Frequency":"Daily"}
task_5 = {"Category": "Recreational", "Colour":"Blue", "Habit":"Read 2 pages", "Frequency":"Daily"}

habits = [task_1, task_2, task_3, task_4, task_5]
print(habits)

#aim for a cleaner print-out of these habits i.e. without the characters.
#create default option for picking the customized category with a customized colour

"""
List all habits

"""

habit = ["Drink 2L of water", "Read 2 pages", "Make someone smile", "Learn something new", "20min walk"]
for tasks in habit:
  print(tasks)

""" 
Habits list by periodicity (printing weekly habits only)
"""

for task in habits:
  if task["Frequency"] == "Weekly":
    print(task)

"""
Longest streak for one habit

Using sample data of habit, 'Make someone smile'/ task_4
# shows the values returned on graph
"""

# Gathered sample data according to 'sample' file
week_one = 5
week_two = 5
week_three = 6
week_four = 7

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

value = week_four  
print("The longest streak for this habit is: " + "value")

""" 
Longest streak overall 
For purposes of this example sample data will be used, the data will be from pre-defined inputs.

"""
# Habits for sample are 'Make someone smile' and 'Drink 2L of water' only, analysed daily(7 days) over 4 weeks 

#Drink 2L of water sample data/ task_1
# append the streaks inside

week_one = 2
week_two = 3
week_three = 4 
week_four = 5

def streak(week_one, week_two, week_three, week_four):
#define the week numbers since its predifined data.
    overall_streak = week_one + week_two + week_three + week_four
  #do the number comparison or a return value
    print("The longest streak in task 1 is" + ":" +)

"""Add a 'reset' option here for the weeks to work below"""

#Make someone smile sample
task_4 

week_one = 4
week_two = 5
week_three = 6
week_four = 7

def streak(week_one, week_two, week_three, week_four):
#define the week numbers since its predifined data.
    overall_streak = week_one + week_two + week_three + week_four
  #do the number comparison or a return value
    print("The longest streak in task 4 is" + ":" +)

#combine the overall data 
print("The longest streak overall is" + ":" +)
