# Puts in the habits and starts the 'check' function not just listing it
class Habits:
    def __init__(self, category, habit):
        self.check = False
        self.category = category
        self.habit = habit

    def edit(self, desc):
        self.desc = desc
        print(f"new desc: {self.desc}") # see if you can't add 'habit' to be edited here too

check_list = []

"""
Takes the daily progress over the 4 weeks
"""

print("Week one progress:")
week_one = int (input())
if int(week_one) < 7:
    print(week_one)
else:
    print("That's a week down!")

print("Week two progress:")
week_two = int (input())
if int(week_two) < 7:      
    print(week_two)
else:
    print("That's another week down!")

print("Week three progress:")
week_three = int (input())
if int(week_three) < 7:
  print(week_three)
else:
    print("Almost there!")

print("Week four progress:")
week_four = int (input())
if int(week_four) < 7:
  print(week_four)
else:
    print("We're done!")

days = [week_one + week_two + week_three + week_four]
 
print(days)

for days in frequency:
  if days == 28:
    print(streaks)

for frequency in days:
    if frequency > 25:
        print("You did it!")
else:
    print("This is our streak." + days)

for frequency in days:
    if frequency < 14:
        print("Impossible, error")
else:
    print("This is our streak over 4 weeks" + days)
    
"""
Weekly over the 4 weeks
"""

print("Week one progress:")
week_1 = int (input())
if int(week_1) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(week_1) >= 2:
    print("error, enter number either '0' or '1'")
    week_1 = int(input())
else: #int(week_1) == 0


print("Week two progress:")
week_2 = int (input())
if int(week_2) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(week_2) >= 2:
    print("error, enter number either '0' or '1'")
    week_2 = int(input())
else: #int(week_2) == 0
    print(week_2)

print("Week three progress:")
week_3 = int (input())
if int(week_3) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(week_3) >= 2:
    print("error, enter number either '0' or '1'")
    week_3 = int(input())
else: #int(week_3) == 0
    print(week_3)

print("Week four progress:")
week_4 = int (input())
if int(week_4) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(week_4) >= 2:
    print("error, enter number either '0' or '1'")
    week_4 = int(input())
else: #int(week_4) == 0
    print(week_4)


weeks = [week_1 + week_2 + week_3 + week_4]

print(weeks)
streaks = weeks
weeks = 4

for w in rate:
    if w > 5:
        print("You did it!")
else:
    print("This is our streak.")

for w in rate:
    if w < 4:
        print("Impossible, error")
else:
    print("This is our streak over 4 weeks")

"""
Weekly streaks over 4 weeks
"""
# did not debug
for weeks in streak:
  if weeks == 7:
    print(streaks)
