# Remove comments and copy file content

# Taking file names from user
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")

# Open files
with open(source, "r") as f1, open(destination, "w") as f2:
    for line in f1:
        # Remove comments
        if not line.strip().startswith("#"):
            f2.write(line)

# Display contents
print("\n--- Source File Content ---")
with open(source, "r") as f1:
    print(f1.read())

print("\n--- Destination File Content (Without Comments) ---")
with open(destination, "r") as f2:
    print(f2.read())