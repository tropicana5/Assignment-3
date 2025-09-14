def divide_numbers(numerator, denominator):
    """
    Divide two numbers safely.

    Parameters:
        numerator (int or float): The top number in the division.
        denominator (int or float): The bottom number in the division.

    Returns:
        float: The result of division if successful.
        None: If an error occurs (prints an error message instead).
    """
    try:
        result = numerator / denominator
        return result
    except ZeroDivisionError:
        print(" Error: Cannot divide by zero.")
    except TypeError:
        print(" Error: Both numerator and denominator must be numbers.")


# Example usage
print(divide_numbers(10, 2))     # 5.0
print(divide_numbers(10, 0))     # Error message
print(divide_numbers(10, "a"))   # Error message
