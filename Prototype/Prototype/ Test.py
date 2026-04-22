# May resemble prototype.py in Code

"""
Welcome screen, Login or Signup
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
task_2 = {"Category": "Social", "Colour":"Yellow", "Habit":"Make someone smile", "Frequency":"Daily"}
task_3 = {"Category": "Educational", "Colour":"Purple", "Habit":"Learn something new", "Frequency":"Weekly"}
task_4 = {"Category": "Health", "Colour":"Pink", "Habit":"20min walk", "Frequency":"Weekly"}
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

Using sample data of habit, 'Make someone smile'/ task_2
# Gathered sample data according to 'sample' file
"""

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
Habits for sample are 'Make someone smile' and 'Drink 2L of water' only, analysed daily(7 days) over 4 weeks 
"""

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
