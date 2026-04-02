# Employee Salary Calculation Program

# Taking input from user
name = input("Enter Employee Name: ")
emp_id = input("Enter Employee ID: ")
department = input("Enter Department: ")
basic_salary = float(input("Enter Basic Salary: "))

# Calculations
DA = 0.92 * basic_salary
HRA = 0.58 * basic_salary
TA = 0.30 * basic_salary
LIC = 500

# Gross and Net Salary
gross_salary = basic_salary + DA + HRA + TA
net_salary = gross_salary - LIC

# Display Output
print("\n----- Employee Details -----")
print("Name:", name)
print("Employee ID:", emp_id)
print("Department:", department)

print("\n----- Salary Details -----")
print("Basic Salary:", basic_salary)
print("DA:", DA)
print("HRA:", HRA)
print("TA:", TA)
print("LIC Deduction:", LIC)
print("Gross Salary:", gross_salary)
print("Net Salary:", net_salary)