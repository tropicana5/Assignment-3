import random

def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.

    Parameters:
        numbers (list): A list of integers or floats.

    Returns:
        float: The average value.
    """
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


# Generate a list of 10 random integers between 1 and 100
random_numbers = [random.randint(1, 100) for _ in range(10)]

# Calculate the average
average = calculate_average(random_numbers)

# Print results
print("Random numbers generated:", random_numbers)
print("Average:", average)