# Menu Driven Calculator

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def mod(a, b):
    return a % b

while True:
    print("\n--- CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == '6':
        print("Exiting Calculator...")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == '1':
        print("Result:", add(a, b))
    elif choice == '2':
        print("Result:", sub(a, b))
    elif choice == '3':
        print("Result:", mul(a, b))
    elif choice == '4':
        print("Result:", div(a, b))
    elif choice == '5':
        print("Result:", mod(a, b))
    else:
        print("Invalid choice!")