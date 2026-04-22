"""
It's an executed 'prototype.py' file
"""

# use this as a sample content...combine with UnitTest.py (as start)

class Habits:
    def __init__(self, name, desc):
        self.check = False
        self.name = name
        self.desc = desc
      
    def edit(self, desc):
        self.desc = desc
      
check_list = []

#getting players check item
def get_item():
    if check_list == []:
        return None
    print("choose an item:")
  user_input = input("")
  for item in check_list:
      print(f"{item.name}")
  user_input = input("which item?")
  for item in check_list:
      if user_input == item.name:
          return item
      get_item()

#add
def add():
    name = input("name: ")
    desc = input("desc: ")
    check_list.append(Check(name, desc))
    
#remove (change 'remove' name to 'delete'
def remove():
    item = get_item()
    check_list.remove(item)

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

---------------
def habit(task_1, task_2, task_3):
