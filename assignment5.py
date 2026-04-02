# Student Management System

students = []

# Function to add student
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")
    students.append({"id": sid, "name": name})
    print("Student added successfully!")

# Function to view students
def view_students():
    if not students:
        print("No students found.")
    else:
        print("\nStudent List:")
        for s in students:
            print("ID:", s["id"], "| Name:", s["name"])

# Function to update student
def update_student():
    sid = input("Enter Student ID to update: ")
    for s in students:
        if s["id"] == sid:
            s["name"] = input("Enter new name: ")
            print("Student updated successfully!")
            return
    print("Student not found.")

# Function to delete student
def delete_student():
    sid = input("Enter Student ID to delete: ")
    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("Student deleted successfully!")
            return
    print("Student not found.")

# Function to search student
def search_student():
    choice = input("Search by (1) ID or (2) Name: ")
    if choice == '1':
        sid = input("Enter ID: ")
        for s in students:
            if s["id"] == sid:
                print("Found:", s)
                return
    elif choice == '2':
        name = input("Enter Name: ")
        for s in students:
            if s["name"].lower() == name.lower():
                print("Found:", s)
                return
    print("Student not found.")

# Menu
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        update_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        search_student()
    elif choice == '6':
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")