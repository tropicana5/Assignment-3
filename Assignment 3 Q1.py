def classify_number(n: int) -> str:
    """Classify the number as Positive, Negative, or Zero."""
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"


# Keep asking until user gives a valid integer
while True:
    user_input = input("Enter an integer: ")
    try:
        number = int(user_input)   # Try converting to int
        result = classify_number(number)
        print(f"The number is: {result}")
        break  # Exit the loop once we succeed
    except ValueError:
        print("Invalid input. Please enter a valid integer.")