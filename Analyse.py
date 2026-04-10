# Dump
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

# Step 7:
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
