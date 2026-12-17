
from datetime import datetime, timedelta


# BOOK CLASS
class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN!")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        isbn = isbn.replace("-", "").replace(" ", "")
        return (
            len(isbn) == 13 and isbn.isdigit()
        ) or (
            len(isbn) == 10 and
            (isbn[:9].isdigit()) and
            (isbn[9].isdigit() or isbn[9].upper() == "X")
        )

    def display(self):
        status = "Available" if self.available else "Issued"

        print("ISBN:", self.isbn)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Status:", status)


# MEMBER CLASS
class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = {}
        self.fine_balance = 0

    def display(self):
        print("Member ID:", self.member_id)
        print("Name:", self.name)
        print("Borrowed Books:", len(self.borrowed_books))
        print("Fine Balance:", self.fine_balance)


# LIBRARY CLASS
class Library:
    BORROW_LIMIT = 3
    FINE_PER_DAY = 5

    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def get_loan_days(cls):
        return 14

    def add_book(self, book):
        if book.isbn in self.books:
            print("Book already exists!")
            return

        self.books[book.isbn] = book
        print("Book added successfully!")

    def add_member(self, member):
        if member.member_id in self.members:
            print("Member already exists!")
            return

        self.members[member.member_id] = member
        print("Member registered successfully!")

    def search_book(self, keyword):
        found = False

        for book in self.books.values():
            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):
                book.display()
                print("--------------------")
                found = True

        if not found:
            print("No matching book found.")

    def issue_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found!")
            return

        if isbn not in self.books:
            print("Book not found!")
            return

        member = self.members[member_id]
        book = self.books[isbn]

        if not book.available:
            print("Book is currently unavailable!")
            return

        if len(member.borrowed_books) >= self.BORROW_LIMIT:
            print("Borrowing limit reached!")
            return

        issue_date = datetime.now()
        due_date = issue_date + timedelta(
            days=self.get_loan_days()
        )

        book.available = False

        member.borrowed_books[isbn] = {
            "issue_date": issue_date,
            "due_date": due_date
        }

        self.transactions.append(
            f"{issue_date}: {member.name} borrowed {book.title}"
        )

        print("Book issued successfully!")
        print("Due Date:", due_date.strftime("%d-%m-%Y"))

    def return_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found!")
            return

        member = self.members[member_id]

        if isbn not in member.borrowed_books:
            print("This book was not borrowed by this member!")
            return

        book = self.books[isbn]

        due_date = member.borrowed_books[isbn]["due_date"]
        return_date = datetime.now()

        late_days = max(0, (return_date.date() - due_date.date()).days)
        fine = late_days * self.FINE_PER_DAY

        member.fine_balance += fine

        book.available = True
        del member.borrowed_books[isbn]

        self.transactions.append(
            f"{return_date}: {member.name} returned {book.title}"
        )

        print("Book returned successfully!")
        print("Late Days:", late_days)
        print("Fine:", fine)
        print("Total Fine Balance:", member.fine_balance)

    def display_books(self):
        if not self.books:
            print("No books in library.")
            return

        for book in self.books.values():
            print("--------------------")
            book.display()

    def transaction_log(self):
        print("\n===== TRANSACTION HISTORY =====")

        if not self.transactions:
            print("No transactions recorded.")
        else:
            for transaction in self.transactions:
                print(transaction)


# MAIN PROGRAM
library = Library()

while True:
    print("\n===== OOP LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Display All Books")
    print("7. View Transaction History")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        isbn = input("Enter ISBN: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        try:
            book = Book(isbn, title, author)
            library.add_book(book)
        except ValueError as e:
            print("Error:", e)

    elif choice == "2":
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")

        member = Member(member_id, name)
        library.add_member(member)

    elif choice == "3":
        keyword = input("Enter Book Title or Author: ")
        library.search_book(keyword)

    elif choice == "4":
        member_id = input("Enter Member ID: ")
        isbn = input("Enter ISBN: ")

        library.issue_book(member_id, isbn)

    elif choice == "5":
        member_id = input("Enter Member ID: ")
        isbn = input("Enter ISBN: ")

        library.return_book(member_id, isbn)

    elif choice == "6":
        library.display_books()

    elif choice == "7":
        library.transaction_log()

    elif choice == "8":
        print("Thank you for using Library System!")
        break

    else:
        print("Invalid choice! Please try again.")
