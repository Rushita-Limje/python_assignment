# Vendor Annual Billing Program

# Taking vendor details
name = input("Enter Vendor Name: ")
year = int(input("Enter Year of Association: "))
contact = input("Enter Contact Number: ")
email = input("Enter Email ID: ")

# Monthly purchases
print("\nEnter purchase amount for each month:")

total = 0

for i in range(1, 13):
    amount = float(input(f"Month {i}: "))
    total += amount

# Annual report
print("\n----- Vendor Details -----")
print("Name:", name)
print("Year of Association:", year)
print("Contact:", contact)
print("Email:", email)

print("\n----- Annual Billing Report -----")
print("Total Annual Purchase:", total)
print("Average Monthly Purchase:", total / 12)