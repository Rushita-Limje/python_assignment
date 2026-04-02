# Tuple Operations Program

# Taking input
nums = tuple(map(int, input("Enter numbers (space separated): ").split()))

# a) Total number of items
print("\nTotal items:", len(nums))

# b) Last item
print("Last item:", nums[-1])

# c) Reverse tuple
print("Reversed tuple:", nums[::-1])

# d) Check if 5 exists
if 5 in nums:
    print("Yes, 5 is present")
else:
    print("No, 5 is not present")

# e) Remove first & last, sort remaining
if len(nums) > 2:
    temp = list(nums[1:-1])   # remove first & last
    temp.sort()
    print("After removing first & last and sorting:", temp)
else:
    print("Not enough elements to perform operation")