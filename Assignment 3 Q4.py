# List of names
names = ["Simba", "Tatenda", "Ethel", "Lisa"]

# Write names to the file
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

print("✅ Names written to names.txt")

# Read and print names from the file
with open("names.txt", "r") as file:
    print("\nNames in file:")
    for line in file:
        print(line.strip())  # .strip() removes newline characters