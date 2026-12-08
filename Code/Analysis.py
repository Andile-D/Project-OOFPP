"""
Added dump
"""

# Puts in the habits and starts the 'check' function not just listing it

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
Daily tracking demo
#Takes the daily progress over the 4 weeks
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

days = [week_one, week_two, week_three, week_four]
frequency = [week_one + week_two + week_three + week_four]
 
print(days)
print(frequency) #See if we can't show frequency as a %
streak = frequency
week = 28

"""
Weekly over the 4 weeks
"""

print("Week one progress:")
wek_one = int (input())
if int(wek_one) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(wek_one) >= 2:
    print("error, enter number either '0' or '1'")
    wek_one = int(input())
else: #int(wek_one) == 0


    print("Week two progress:")
wek_two = int (input())
if int(wek_two) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(wek_two) >= 2:
    print("error, enter number either '0' or '1'")
    wek_two = int(input())
else: #int(wek_two) == 0
    print(wek_two)

print("Week three progress:")
wek_three = int (input())
if int(wek_three) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(wek_three) >= 2:
    print("error, enter number either '0' or '1'")
    wek_three = int(input())
else: #int(wek_three) == 0
    print(wek_three)

print("Week four progress:")
wek_four = int (input())
if int(wek_four) < 2 == 1:
    print("Jotting this") # this line does nothing
elif int(wek_four) >= 2:
    print("error, enter number either '0' or '1'")
    wek_four = int(input())
else: #int(wek_four) == 0
    print(wek_four)


day = [wek_one, wek_two, wek_three, wek_four]
rate = [wek_one + wek_two + wek_three + wek_four]

print(day)
print(rate) #See if we can't show frequency as a %
streaks = rate
wek = 4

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


#compares streaks 
"""
Daily streaks over 4 weeks
"""
# did not debug
for streeks in frequency:
  if streeks == 28:
    print(streeks)

"""
Weekly streaks over 4 weeks
"""
# did not debug
for strek in rate:
  if strek == 7:
    print(strek)

"""
Message respsonses
"""
