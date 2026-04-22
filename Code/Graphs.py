# Did not debug anything.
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
