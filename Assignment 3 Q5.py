# Sample list of Celsius temperatures
celsius_temps = [0, 12, 24, 30, 40]

# Use lambda + map to convert to Fahrenheit
fahrenheit_temps = list(map(lambda c: c * 9/5 + 32, celsius_temps))

# Print results
print("Celsius temperatures:   ", celsius_temps)
print("Fahrenheit temperatures:", fahrenheit_temps)
