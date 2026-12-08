def main():
    print("Habit Tracker")
    print("1. Create habit")
    print("2. Edit habit")
    print("3. Delete habit")
    print("4. Review progress")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Create habit selected")
    elif choice == "2":
        print("Edit habit selected")
    elif choice == "3":
        print("Delete habit selected")
    elif choice == "4":
        print("Review progress selected")
    else:
        print("Invalid option")


if __name__ == "__main__":
    main()
