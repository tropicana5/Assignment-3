while True:
    try:
        user_input = input("Enter a number: ")
        number = float(user_input)   # Try converting to float (works for int or decimal)
        print(f"You entered: {number}")
        break  # Exit loop if conversion succeeds
    except ValueError:
        print("❌ Invalid input. Please enter a valid number.")