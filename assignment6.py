# Inventory List Operations

# Taking input list from user
items = list(map(int, input("Enter item numbers (space separated): ").split()))

# a) Total number of items
print("\nTotal number of items:", len(items))

# b) Last item
print("Last item in the list:", items[-1])

# c) Sorted list
sorted_items = sorted(items)
print("Sorted list:", sorted_items)

# d) Check if 515 exists
if 515 in items:
    print("Yes, 515 is present in the list")
else:
    print("No, 515 is not present in the list")

# e) Add 121 and 321, then sort
items.append(121)
items.append(321)
items.sort()

print("Updated sorted list after adding 121 and 321:", items)