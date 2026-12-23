class Book:

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def display(self):
        print("\n---------- BOOK DETAILS ----------")
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("----------------------------------")


class Member:

    def __init__(self, member_id, name, phone):
        self.member_id = member_id
        self.name = name
        self.phone = phone

    def display(self):
        print("\n---------- MEMBER DETAILS ----------")
        print("Member ID:", self.member_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("------------------------------------")


class Library:

    BOOK_FILE = "books.txt"
    MEMBER_FILE = "members.txt"
    ISSUE_FILE = "issued_books.txt"

    # Add New Book
    def add_book(self):

        book_id = input("Enter Book ID: ")

        if self.find_book(book_id):
            print("Book ID already exists!")
            return

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)

        with open(self.BOOK_FILE, "a") as file:
            file.write(f"{book.book_id},{book.title},{book.author}\n")

        print("\nBook added successfully!")

    # Find Book
    def find_book(self, book_id):

        try:
            with open(self.BOOK_FILE, "r") as file:

                for record in file:
                    details = record.strip().split(",")

                    if details[0] == book_id:
                        return details

        except FileNotFoundError:
            return None

        return None

    # View All Books
    def view_books(self):

        try:
            with open(self.BOOK_FILE, "r") as file:
                records = file.readlines()

            if not records:
                print("\nNo books available!")
                return

            for record in records:

                details = record.strip().split(",")

                book = Book(details[0], details[1], details[2])
                book.display()

        except FileNotFoundError:
            print("\nNo books available!")

    # Search Book
    def search_book(self):

        book_id = input("Enter Book ID: ")

        details = self.find_book(book_id)

        if details:

            book = Book(details[0], details[1], details[2])
            book.display()

        else:
            print("\nBook not found!")

    # Register Member
    def register_member(self):

        member_id = input("Enter Member ID: ")

        if self.find_member(member_id):
            print("Member ID already exists!")
            return

        name = input("Enter Member Name: ")
        phone = input("Enter Phone Number: ")

        member = Member(member_id, name, phone)

        with open(self.MEMBER_FILE, "a") as file:
            file.write(
                f"{member.member_id},{member.name},{member.phone}\n"
            )

        print("\nMember registered successfully!")

    # Find Member
    def find_member(self, member_id):

        try:
            with open(self.MEMBER_FILE, "r") as file:

                for record in file:
                    details = record.strip().split(",")

                    if details[0] == member_id:
                        return details

        except FileNotFoundError:
            return None

        return None

    # View All Members
    def view_members(self):

        try:
            with open(self.MEMBER_FILE, "r") as file:
                records = file.readlines()

            if not records:
                print("\nNo members registered!")
                return

            for record in records:

                details = record.strip().split(",")

                member = Member(
                    details[0],
                    details[1],
                    details[2]
                )

                member.display()

        except FileNotFoundError:
            print("\nNo members registered!")

    # Issue Book
    def issue_book(self):

        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        book = self.find_book(book_id)
        member = self.find_member(member_id)

        if not book:
            print("\nBook not found!")
            return

        if not member:
            print("\nMember not found!")
            return

        if self.is_book_issued(book_id):
            print("\nThis book is already issued!")
            return

        with open(self.ISSUE_FILE, "a") as file:
            file.write(f"{book_id},{member_id}\n")

        print("\nBook issued successfully!")

    # Check Whether Book Is Issued
    def is_book_issued(self, book_id):

        try:
            with open(self.ISSUE_FILE, "r") as file:

                for record in file:
                    details = record.strip().split(",")

                    if details[0] == book_id:
                        return True

        except FileNotFoundError:
            return False

        return False

    # Return Book
    def return_book(self):

        book_id = input("Enter Book ID to return: ")

        try:
            with open(self.ISSUE_FILE, "r") as file:
                records = file.readlines()

            found = False
            updated_records = []

            for record in records:

                details = record.strip().split(",")

                if details[0] == book_id:
                    found = True
                else:
                    updated_records.append(record)

            if found:

                with open(self.ISSUE_FILE, "w") as file:
                    file.writelines(updated_records)

                print("\nBook returned successfully!")

            else:
                print("\nThis book was not issued!")

        except FileNotFoundError:
            print("\nNo issued books found!")


# MAIN PROGRAM

library = Library()

while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")

    print("1. Add New Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Register Member")
    print("5. View All Members")
    print("6. Issue Book")
    print("7. Return Book")
    print("8. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.register_member()

    elif choice == "5":
        library.view_members()

    elif choice == "6":
        library.issue_book()

    elif choice == "7":
        library.return_book()

    elif choice == "8":
        print("\nThank you for using Library Management System!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")