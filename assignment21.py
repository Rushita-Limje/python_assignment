import pandas as pd

# Read CSV file
df = pd.read_csv("books.csv")

# a) Print complete report
def show_all_books():
    print("\n--- Complete Book Report ---")
    print(df)

# b) Books by author
def books_by_author():
    author = input("Enter author name: ")
    result = df[df['author'].str.lower() == author.lower()]
    print("\nBooks by", author)
    print(result)

# c) Books by publisher
def books_by_publisher():
    publisher = input("Enter publisher name: ")
    result = df[df['publisher'].str.lower() == publisher.lower()]
    print("\nBooks by", publisher)
    print(result)

# d) Cheapest & costliest books
def cheapest_costliest():
    min_price = df['price'].min()
    max_price = df['price'].max()

    print("\nCheapest Book:")
    print(df[df['price'] == min_price][['title', 'price']])

    print("\nCostliest Book:")
    print(df[df['price'] == max_price][['title', 'price']])

# e) Sort by year
def sort_by_year():
    sorted_df = df.sort_values(by='year')
    print("\nBooks sorted by year:")
    print(sorted_df)

# Menu Driven Program
while True:
    print("\n--- Book Management System ---")
    print("1. Show all books")
    print("2. Search books by author")
    print("3. Search books by publisher")
    print("4. Cheapest & Costliest books")
    print("5. Sort books by year")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        show_all_books()
    elif choice == '2':
        books_by_author()
    elif choice == '3':
        books_by_publisher()
    elif choice == '4':
        cheapest_costliest()
    elif choice == '5':
        sort_by_year()
    elif choice == '6':
        print("Exiting...")
        break
    else:
        print("Invalid choice!")