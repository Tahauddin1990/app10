
choice = -1
computer_parts = []


def print_menu():
    print("Please enter a valid option")
    print("1. Computer")
    print("2. Keyboard")
    print("3. Mouse")
    print("4. Monitor")
    print("5. CPU")
    print("6. RAM")
    print("7. HDMI")
    print("0. Exit")

print_menu()

while choice != 0:
    if choice in 1234567:
        if choice == "1":
            print("Adding {} to the list ".format(choice))
            computer_parts.append("Computer")
        elif choice == "2":
            print("Adding {} to the list ".format(choice))
            computer_parts.append("Keyboard")
        elif choice == "3":
            print("Adding {} to the list ".format(choice))
            computer_parts.append("Mouse")
        elif choice == "4":
            print("Adding {} to the list ".format(choice))
            computer_parts.append("Monitor")
        elif choice == "5":
            print("Adding {} to the list ".format(choice))
            computer_parts.append("CPU")
        elif choice == "6":
            print("Adding {} to the list ".format(choice))
            computer_parts.append("RAM")
        elif choice == "7":
            print("Adding {} to the list ".format(choice))
            computer_parts.append("HDMI")
        choice = input("Enter number to add")
    else:
        print_menu()
        choice = input("Enter number to add")


