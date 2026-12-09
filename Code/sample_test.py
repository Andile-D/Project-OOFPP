"""
This is an executed 'prototype.py' file
"""

class Habits:
    def __init__(self, name):
        self.check = False
        self.name = name


check_list = []


def get_item():
    if check_list == []:
        return None

    print("choose an item:")
    for item in check_list:
        print(item.name)

    user_input = input("which item?")
    for item in check_list:
        if user_input == item.name:
            return item

    return None


def add():
    name = input("name: ")
    check_list.append(Habits(name))


def remove():
    item = get_item()
    if item is not None:
        check_list.remove(item)


def check():
    item = get_item()
    if item is not None:
        item.check = True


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


if __name__ == "__main__":
    main()
