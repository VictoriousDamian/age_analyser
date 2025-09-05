print("👋 Welcome to the Age Analyzer Program!")

while True:
    # Collect user input
    my_name = input("What's your name? ")
    my_age = int(input("How old are you? "))
    my_height = input("How tall are you? ")

    # Display user details
    print("\n--- Results ---")
    print(f"My name is {my_name}")
    print(f"My age is {my_age}")
    print(f"My height is {my_height}")

    # Age in the future
    future_age = my_age + 10
    print(f"In 10 years, you will be {future_age} years old!")

    # Age categories
    if my_age >= 65:
        print("You are a senior citizen.")
    elif my_age >= 20:
        print("You are an adult citizen.")
    elif my_age >= 13:
        print("You are a teenager.")
    elif my_age >= 5:
        print("You are still a child.")
    else:
        print("You are a toddler.")

    # Ask if the user wants to continue
    choice = input("\nDo you want to check another person? (yes/no): ").lower()
    if choice == "no":
        print("\n👋 Goodbye! Thanks for using the Age Analyzer Program.")
        break
