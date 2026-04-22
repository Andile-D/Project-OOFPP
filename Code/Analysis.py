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
The graph for weekly habits
"""

import matplotlib.pyplot as plot
import sample

time_span = list("One", "Two", "Three", "Four") # this is the key/the week
sample_values = list() # put the correct values name and the values inside
height = 0.2
colour = 'yellow'

plot.barh(sample_values, time_span, height = height, colour = colour)

plot.xlabel('Number of people') # see if this is right
plot.ylabel('Week')
plot.title('Making someone smile') # the habit name needs to default here

plot.show()

"""
The graph for daily habits
"""
# see if this will come out right

import matplotlib.pyplot as plot
import sample # needs to import the data 

time_span = list("One", "Two", "Three", "Four", "Five", "Six", "Seven") # this is the key/the week
sample_values = list() # put the correct values name and the values inside
height = 0.2
colour = 'green'

plot.barh(sample_values, time_span, height = height, colour = colour)

plot.xlabel('Number of people') # see if this is right
plot.ylabel('Daily')
plot.title('Making someone smile') # the habit name needs to default here

plot.show()
