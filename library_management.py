"""Library Management System
Concepts used: Conditional statements, Loops, Functions, Operators, OOP
"""


class Book:
    """Represents a single book in the library."""

    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies          # total copies owned
        self.available = copies       # copies currently on the shelf

    def __str__(self):
        return (f"[{self.book_id}] {self.title} by {self.author} "
                f"| Available: {self.available}/{self.copies}")


class Member:
    """Represents a library member."""

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}            # book_id -> days borrowed so far


class Library:
    LOAN_PERIOD = 14                  # days allowed without fine
    FINE_PER_DAY = 5                  # rupees per late day
    MAX_BOOKS = 3                     # books a member can hold

    def __init__(self):
        self.books = {}
        self.members = {}

    # ---------- book functions ----------
    def add_book(self, book_id, title, author, copies):
        if book_id in self.books:
            print("A book with this ID already exists.")
        elif copies <= 0:
            print("Copies must be greater than 0.")
        else:
            self.books[book_id] = Book(book_id, title, author, copies)
            print("Book added successfully.")

    def view_books(self):
        if not self.books:
            print("No books in the library.")
            return
        for book in self.books.values():
            print(book)

    def search_books(self, keyword):
        keyword = keyword.lower()
        found = False
        for book in self.books.values():
            if keyword in book.title.lower() or keyword in book.author.lower():
                print(book)
                found = True
        if not found:
            print("No matching books found.")

    # ---------- member functions ----------
    def add_member(self, member_id, name):
        if member_id in self.members:
            print("Member ID already exists.")
        else:
            self.members[member_id] = Member(member_id, name)
            print(f"Member {name} registered.")

    # ---------- issue / return ----------
    def issue_book(self, member_id, book_id):
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if member is None:
            print("Member not found.")
        elif book is None:
            print("Book not found.")
        elif book.available == 0:
            print("Sorry, no copies available right now.")
        elif len(member.borrowed) >= self.MAX_BOOKS:
            print(f"Limit reached: only {self.MAX_BOOKS} books allowed per member.")
        elif book_id in member.borrowed:
            print("This member already has this book.")
        else:
            book.available -= 1
            member.borrowed[book_id] = 0
            print(f"'{book.title}' issued to {member.name}.")

    def return_book(self, member_id, book_id, days_kept):
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if member is None or book is None:
            print("Invalid member or book ID.")
        elif book_id not in member.borrowed:
            print("This member has not borrowed this book.")
        else:
            del member.borrowed[book_id]
            book.available += 1
            late_days = days_kept - self.LOAN_PERIOD
            if late_days > 0:
                print(f"Returned late by {late_days} day(s). "
                      f"Fine: Rs. {late_days * self.FINE_PER_DAY}")
            else:
                print("Book returned on time. No fine.")

    def view_members(self):
        if not self.members:
            print("No members registered.")
        for m in self.members.values():
            print(f"[{m.member_id}] {m.name} | Books held: {len(m.borrowed)}")


def read_int(prompt):
    """Keep asking until the user enters a valid whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number.")


def main():
    lib = Library()
    # sample data so the demo is not empty
    lib.add_book(1, "Python Crash Course", "Eric Matthes", 3)
    lib.add_book(2, "Clean Code", "Robert Martin", 2)
    lib.add_member(101, "Ravi")

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book\n2. View Books\n3. Search Books\n4. Register Member")
        print("5. View Members\n6. Issue Book\n7. Return Book\n8. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            lib.add_book(read_int("Book ID: "), input("Title: "),
                         input("Author: "), read_int("Copies: "))
        elif choice == "2":
            lib.view_books()
        elif choice == "3":
            lib.search_books(input("Search keyword: "))
        elif choice == "4":
            lib.add_member(read_int("Member ID: "), input("Name: "))
        elif choice == "5":
            lib.view_members()
        elif choice == "6":
            lib.issue_book(read_int("Member ID: "), read_int("Book ID: "))
        elif choice == "7":
            lib.return_book(read_int("Member ID: "), read_int("Book ID: "),
                            read_int("Days kept: "))
        elif choice == "8":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
