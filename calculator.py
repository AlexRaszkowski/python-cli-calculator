# Function to ask if the user wants to continue
def ask_continue():
    """Ask the user if they want to calculate again. Returns True/False."""
    while True:
        answer = input("Do you want to calculate again? (y/n): ").strip().lower()
        if answer == "y":
            return True
        elif answer == "n":
            return False
        else:
            print("Please type 'y' for yes or 'n' for no.")

# Main loop
while True:
    # Get user input as floats
    first_num = input("What's the first number: ")
    second_num = input("What's the second number: ")

    if first_num or second_num or choice == "q" or first_num or second_num or choice == "quit":
        break
    elif first_num or second_num != "q" or first_num or second_num != "quit":
        float(first_num, second_num)
   


    # Show menu
    print("1). Add")
    print("2). Subtract")
    print("3). Multiply")
    print("4). Divide")

    # Get operation choice
    choice = input("What would you like to do? ").strip().title()

    # Perform calculation based on choice
    if choice == "Add" or choice == "+" or choice == "1":
        print(first_num, "+", second_num, "=", first_num + second_num)

    elif choice == "Subtract" or choice == "-" or choice == "2":
        print(first_num, "-", second_num, "=", first_num - second_num)

    elif choice == "Multiply" or choice == "*" or choice == "3":
        print(first_num, "*", second_num, "=", first_num * second_num)

    elif choice == "Divide" or choice == "/" or choice == "4":
        if second_num == 0:
            print("You cannot divide by 0, please select a different number")
        else:
            print(first_num, "/", second_num, "=", first_num / second_num)

    else:
        print("Please select one of the options listed")

    # Ask if the user wants to repeat
    if not ask_continue():
        print("Goodbye!")
        break