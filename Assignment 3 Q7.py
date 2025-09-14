# Define a custom exception
class NegativeNumberError(Exception):
    """Exception raised when a negative number is encountered."""
    pass


def check_positive(number):
    """
    Check if a number is positive.
    Raises NegativeNumberError if the number is negative.
    """
    if number < 0:
        raise NegativeNumberError(f" Error: {number} is a negative number.")
    else:
        print(f"{number} is positive (or zero).")


# Demonstration
try:
    check_positive(17)   # Should pass
    check_positive(-9)   # Should raise exception
except NegativeNumberError as e:
    print(e)