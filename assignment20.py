# Library Management System

# Book class
class Book:
    def __init__(self, title):
        self.title = title
        self.available = True


# Member class
class Member:
    def __init__(self, name):
        self.name = name


# Library class
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title):
        book = Book(title)
        self.books.append(book)
        print("Book added successfully!")

    def display_books(self):
        if not self.books:
            print("No books available.")
        else:
            print("\nBooks in Library:")
            for book in self.books:
                status = "Available" if book.available else "Not Available"
                print(f"{book.title} - {status}")

    def lend_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.available:
                    book.available = False
                    print("Book issued successfully!")
                else:
                    print("Book is already issued.")
                return
        print("Book not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                if not book.available:
                    book.available = True
                    print("Book returned successfully!")
                else:
                    print("Book was not issued.")
                return
        print("Book not found.")


# Create library object
library = Library()

# Menu-driven program
while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Lend Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        title = input("Enter book title: ")
        library.add_book(title)

    elif choice == '2':
        library.display_books()

    elif choice == '3':
        title = input("Enter book title to lend: ")
        library.lend_book(title)

    elif choice == '4':
        title = input("Enter book title to return: ")
        library.return_book(title)

    elif choice == '5':
        print("Exiting Library System...")
        break

    else:
        print("Invalid choice!")