# File Handling: Copy content in uppercase

# Open source file
with open("input.txt", "r") as f1:
    content = f1.read()

# Convert to uppercase
content_upper = content.upper()

# Write to new file
with open("output.txt", "w") as f2:
    f2.write(content_upper)

print("Content copied to output.txt in uppercase!")