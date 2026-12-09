"""
Graphs for habits
"""

import matplotlib.pyplot as plot


def graph_habits(habit_names, habit_values, frequency):
    if frequency == "weekly":
        colour = "green"
        ylabel = "Week"
    else:
        colour = "orange"
        ylabel = "Day"

    plot.barh(habit_names, habit_values, height=0.2, color=colour)
    plot.xlabel("Number of completions")
    plot.ylabel(ylabel)
    plot.title("Habit progress")
    plot.show()
