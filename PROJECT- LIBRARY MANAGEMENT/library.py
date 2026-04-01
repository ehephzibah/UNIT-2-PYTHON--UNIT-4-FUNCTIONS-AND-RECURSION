library_books = ["Python Basics", "Java Programming", "Data Structures", "Web Development"]



def display_books():
    print("\nBooks currently available:")
    for book in library_books:
        print("-", book)



def borrow_book():
    display_books()
    book_name = input("\nEnter the book name to borrow: ")

    if book_name in library_books:
        library_books.remove(book_name)
        print("You have borrowed:", book_name)
    else:
        print("Sorry, the book is not available.")



def return_book():
    book_name = input("\nEnter the book name to return: ")
    library_books.append(book_name)
    print("Thank you for returning:", book_name)



def search_book():
    book_name = input("\nEnter the book name to search: ")
    if book_name in library_books:
        print("Book is available.")
    else:
        print("Book is not available.")



def add_book():
    book_name = input("\nEnter new book name: ")
    library_books.append(book_name)
    print("Book added successfully.")



def remove_book():
    book_name = input("\nEnter book name to remove: ")
    if book_name in library_books:
        library_books.remove(book_name)
        print("Book removed successfully.")
    else:
        print("Book not found.")



def count_books():
    print("\nTotal books available:", len(library_books))



def exit_system():
    print("Thank you for using the library system.")



while True:
    print("\n===== Library Menu =====")
    print("1. Display Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Add Book")
    print("6. Remove Book")
    print("7. Count Books")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        display_books()
    elif choice == 2:
        borrow_book()
    elif choice == 3:
        return_book()
    elif choice == 4:
        search_book()
    elif choice == 5:
        add_book()
    elif choice == 6:
        remove_book()
    elif choice == 7:
        count_books()
    elif choice == 8:
        exit_system()
        break
    else:
        print("Invalid choice. Please try again.")