def calculate_average(*args):
    """
    Calculate the average of a variable number of numeric arguments.

    Parameters:
        *args (float or int): Any number of numeric values.

    Returns:
        float: The average of the provided numbers.
        None: If no arguments are provided.

    Example:
        >>> calculate_average(10, 20, 30)
        20.0
        >>> calculate_average()
        None
    """
    if not args:  # Check if no arguments are provided
        return None
    return sum(args) / len(args)


# Example usage
print(calculate_average(5, 10, 15))   # 10.0
print(calculate_average(100))         # 100.0
print(calculate_average())            # None