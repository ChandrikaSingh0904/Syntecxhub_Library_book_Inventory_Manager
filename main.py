from library import Library


def menu():

    library = Library()

    while True:

        print("\n" + "=" * 40)
        print("📚 LIBRARY BOOK INVENTORY MANAGER")
        print("=" * 40)

        print("1. Add Book")
        print("2. Search Book by Title")
        print("3. Search Book by Author")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Show All Books")
        print("7. Library Report")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":

            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")

            library.add_book(title, author)


        elif choice == "2":

            title = input("Enter Book Title: ")

            library.search_by_title(title)


        elif choice == "3":

            author = input("Enter Author Name: ")

            library.search_by_author(author)


        elif choice == "4":

            title = input("Enter Book Title to Issue: ")

            library.issue_book(title)


        elif choice == "5":

            title = input("Enter Book Title to Return: ")

            library.return_book(title)


        elif choice == "6":

            library.show_all_books()


        elif choice == "7":

            library.report()


        elif choice == "8":

            print("Thank you for using Library Book Inventory Manager!")
            break


        else:

            print("Invalid choice. Please try again.")



if __name__ == "__main__":
    menu()