# Library Management System

class Book:
    def _init_(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.__isbn = isbn
        self.available = available

    def get_isbn(self):
        return self.__isbn

    def set_isbn(self, new_isbn):
        self.__isbn = new_isbn

    def display_info(self):
        status = "Available" if self.available else "Not Available"
        print(f"Title: {self.title}, Author: {self.author}, ISBN: {self.__isbn}, Status: {status}")


class Member:
    def _init_(self, name, membership_id):
        self.name = name
        self.__membership_id = membership_id
        self.borrowed_books = []

    def get_membership_id(self):
        return self.__membership_id

    def set_membership_id(self, new_id):
        self.__membership_id = new_id

    def borrow_book(self, book):
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed '{book.title}'.")
        else:
            print(f"Sorry, '{book.title}' is not available.")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.available = True
            self.borrowed_books.remove(book)
            print(f"{self.name} returned '{book.title}'.")
        else:
            print(f"{self.name} did not borrow '{book.title}'.")


class StaffMember(Member):
    def _init_(self, name, membership_id, staff_id):
        super()._init_(name, membership_id)
        self.staff_id = staff_id

    def add_book(self, library, book):
        library.add_book(book)
        print(f"Staff member {self.name} added '{book.title}' to the library.")


class Library:
    def _init_(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        print("\nLibrary Books:")
        for book in self.books:
            book.display_info()
        print("")


if _name_ == "_main_":
    library = Library()
    staff = StaffMember("Omar", "M001", "S101")
    book1 = Book("1984", "George Orwell", "123456")
    book2 = Book("Pride and Prejudice", "Jane Austen", "654321")

    staff.add_book(library, book1)
    staff.add_book(library, book2)

    library.display_books()

    member = Member("Alaa", "M002")
    member.borrow_book(book1)
    member.borrow_book(book2)

    library.display_books()

    member.return_book(book1)
    library.display_books()