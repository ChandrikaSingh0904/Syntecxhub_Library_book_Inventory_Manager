import json
import os
from book import Book


class Library:

    def __init__(self):
        self.filename = "books.json"
        self.books = []              # List to store Book objects
        self.book_lookup = {}        # Dictionary for quick lookup
        self.load_books()

    # Load books from JSON file
    def load_books(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)

                    for item in data:
                        book = Book.from_dict(item)
                        self.books.append(book)
                        self.book_lookup[book.title.lower()] = book

            except json.JSONDecodeError:
                self.books = []
                self.book_lookup = {}

    # Save books to JSON file
    def save_books(self):
        data = []

        for book in self.books:
            data.append(book.to_dict())

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    # Add a new book
    def add_book(self, title, author):
        key = title.lower()

        if key in self.book_lookup:
            print("Book already exists!")
            return

        book = Book(title, author)

        self.books.append(book)
        self.book_lookup[key] = book

        self.save_books()

        print("Book added successfully!")

    # Search book by title
    def search_by_title(self, title):
        key = title.lower()

        if key in self.book_lookup:
            book = self.book_lookup[key]

            print("\nBook Found")
            print("Title:", book.title)
            print("Author:", book.author)
            print("Status:", "Issued" if book.issued else "Available")

        else:
            print("Book not found!")

    # Search books by author
    def search_by_author(self, author):
        found = False

        for book in self.books:
            if book.author.lower() == author.lower():

                print("\nBook Found")
                print("Title:", book.title)
                print("Status:", "Issued" if book.issued else "Available")

                found = True

        if not found:
            print("No books found by this author.")

    # Issue a book
    def issue_book(self, title):
        key = title.lower()

        if key not in self.book_lookup:
            print("Book not found!")
            return

        book = self.book_lookup[key]

        if book.issued:
            print("Book is already issued.")

        else:
            book.issued = True
            self.save_books()
            print("Book issued successfully!")

    # Return a book
    def return_book(self, title):
        key = title.lower()

        if key not in self.book_lookup:
            print("Book not found!")
            return

        book = self.book_lookup[key]

        if not book.issued:
            print("Book is already available.")

        else:
            book.issued = False
            self.save_books()
            print("Book returned successfully!")

    # Display all books
    def show_all_books(self):
        if len(self.books) == 0:
            print("No books available.")
            return

        print("\n===== ALL BOOKS =====")

        for book in self.books:
            print("\nTitle:", book.title)
            print("Author:", book.author)
            print("Status:", "Issued" if book.issued else "Available")

    # Generate report
    def report(self):
        total_books = len(self.books)

        issued_books = 0

        for book in self.books:
            if book.issued:
                issued_books += 1

        available_books = total_books - issued_books

        print("\n===== LIBRARY REPORT =====")
        print("Total Books:", total_books)
        print("Issued Books:", issued_books)
        print("Available Books:", available_books)