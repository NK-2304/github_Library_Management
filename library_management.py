"""Constructing the Book Class:

Start by defining a Book class with attributes like title, author, ISBN, and borrowing status. Understand the role of constructors in Python and how to manage object 
states with boolean flags.

🔹 Creating Book Instances:
Learn to instantiate objects using our Book class. We'll create multiple books such as "Python Crash Course" by Eric Matthes, enhancing your understanding of object 
initialization in Python.

🔹 Implementing String Representation:
Implement the str method to define how book objects are represented as strings, making it easier to print and display book details effectively.

🔹 Building the Library Class:
Develop a Library class that manages a collection of books. Explore methods to add books to the library and understand the importance of list structures in managing 
collections.

🔹 Expanding Library Functionality:
Add functionalities like borrowing and returning books. Learn to track which user has borrowed a book and ensure that operations like adding and removing books from the 
collection are handled correctly.

🔹 Managing Users:
Introduce a User class to handle library patrons, including attributes like user ID, name, and email. Discover how to manage user registrations and updates within the 
library system.

🔹 Practical Application:
Simulate real-world operations in a library system by creating users, adding books to the library, and managing borrowings and returns. This practical application helps 
solidify your understanding of Python and object-oriented programming."""

from time import time
from functools import wraps

def time_decorator(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start_time = time()
        function = func(*args,**kwargs)
        end_time = time()
        run_time = end_time - start_time
        print(f"[PERFORMANCE] '{func.__name__}' finished in {run_time} seconds")
        return function
    return wrapper

def logger_decorator(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        arg_str = ", ".join([repr(i) for i in args] + [f"{k} : {repr(v)}" for k , v in kwargs.items()])
        print(f"\n[LOGGER] Calling function '{func.__name__}' with args: ({arg_str})")
        print("--------------------------------------------------------------------------------------")
        value = func(*args,**kwargs)
        print("--------------------------------------------------------------------------------------")
        print(f"[LOGGER] Function '{func.__name__}' returned: {repr(value)}")
        return value
    return wrapper

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = str(isbn)
        self.is_borrowed = False
        self.borrowed_by = None

    def __str__(self):
        borrowed_status = f"Yes, by {self.borrowed_by}" if self.is_borrowed else "No"
        return (f"Title : {self.title}, "
                f"Author : {self.author}, "
                f"ISBN Number : {self.isbn}, "
                f"Borrowed : {borrowed_status}")
    
class User:
    def __init__(self, user_id, name, email):
        self.user_id = str(user_id)
        self.name = name
        self.email = email

    def __str__(self):
        return (f"User ID : {self.user_id}, "
                f"Name : {self.name}, "
                f"email : {self.email}")

class Library:
    def __init__(self):
        self.books = []
        self.users = {}
    
    @logger_decorator
    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' is added to the library")
    
    @time_decorator
    @logger_decorator
    def list_books(self):
        if not self.books:
            print("No books is available in the library")
        for book in self.books:
            print(book)
    
    @time_decorator
    @logger_decorator
    def search_book(self, isbn=None, title=None, author=None):
        isbn = str(isbn) if isbn is not None else None
        matching_books = set()
        for book in self.books:
            if isbn and book.isbn == isbn:
                matching_books.add(book)
                continue
        
            if title and title.lower() in book.title.lower():
                matching_books.add(book)
                continue

            if author and author.lower() in book.author.lower():
                matching_books.add(book)
                continue

        if not matching_books:
            print("Book is not available")
        else:
            for book in matching_books:
                print(book)

    @logger_decorator
    def borrow_book(self, isbn, user_id):
        isbn = str(isbn)
        user_id = str(user_id)
        if user_id not in self.users:
            print(f"User ID {user_id} does not exist")
            return
        
        for book in self.books:
            if book.isbn == isbn and not book.is_borrowed:
                book.is_borrowed = True
                book.borrowed_by = user_id
                print(f"User {self.users[user_id].name} had borrowed '{book.title}'")
                return
        print("Book is either unavailable or already borrowed.")

    @logger_decorator
    def return_book(self,isbn,user_id):
        isbn = str(isbn)
        user_id = str(user_id)
        for book in self.books:
            if book.isbn == isbn and book.is_borrowed and book.borrowed_by == user_id:
                book.is_borrowed = False
                book.borrowed_by = None
                print(f"User {self.users[user_id].name} had returned '{book.title}'")
                return
        print("Book is not available. Or has not been borrowed, or has not been borrowed by this user")

    @logger_decorator
    def remove_book(self,isbn):
        isbn = str(isbn)
        for book in self.books:
            if book.isbn == isbn:
                if book.is_borrowed:
                    print(f"Couldn't able to remove cuz it is borrowed by user {book.borrowed_by}")
                    return
                confirm = input(f"Are you sure you want to remove '{book.title} by '{book.author}'? (y/n): ")
                if confirm.lower() == 'y':
                    self.books.remove(book)
                print(f"Book is removed from the library")
                return
        print(f"There were no books for this isbn code")
    
    @logger_decorator
    def add_user(self,user):
        if user.user_id in self.users:
            print(f"User Id {user.user_id} already exists")
            return
        self.users[user.user_id] = user 
        print(f"User '{user.name}' added with Id {user.user_id}.")

    @time_decorator
    @logger_decorator
    def search_user(self, user_id=None, name=None, email=None):
        user_id = str(user_id) if user_id is not None else None
        matching_users = set()
        for user in self.users.values():
            if user_id and user.user_id == user_id:
                matching_users.add(user)
                continue
            
            if name and name.lower() in user.name.lower():
                matching_users.add(user)
                continue

            if email and email.lower() in user.email.lower():
                matching_users.add(user)
                continue

        if not matching_users:
            print("User is not found")
        else:
            for user in matching_users:
                print(user)

    @time_decorator
    @logger_decorator
    def list_users(self):
        if not self.users:
            print("No user registered")
            return
        for user in self.users.values():
            print(user)

    @logger_decorator
    def update_user(self, user_id, name=None, email=None):
        user_id = str(user_id)
        if user_id not in self.users:
            print("User not found")
            return
        if name:
            self.users[user_id].name = name
            print(f"Modified user info: {self.users[user_id]}")
        if email:
            self.users[user_id].email = email
            print(f"Modified user info: {self.users[user_id]}")

    @logger_decorator
    def delete_user(self, user_id):
        user_id = str(user_id)
        if user_id in self.users:
            del self.users[user_id]
            print(f"User {user_id} deleted")
        else:
            print("User not found")
        
library = Library()

def get_valid_option():
    while True:
        try:
            option = int(input("Enter the option: "))
            print()
            return option
        except ValueError:
            print("Please enter a valid option")
        
def handle_user_menu():
    user_is_running = True
    while user_is_running:
        print()
        print("*************************")
        print("1. Display the books")
        print("2. Search a book")
        print("3. Borrow book")
        print("4. Return book")
        print("5. Add user")
        print("6. search user")
        print("7. Modify the user info")
        print("8. Exit user menu")
        print("*************************")
        print()
        user_opt = get_valid_option()
        if user_opt == 1:
            library.list_books()
        elif user_opt == 2:
            print("***********************************")
            print("1. Search a book by its name")
            print("2. Search a book by its isbn id")
            print("3. Search a book by its author name")
            print("***********************************")
            print()
            search_opt = get_valid_option()
            if search_opt == 1:
                title = input("Enter the name of the book: ")
                library.search_book(title = title)
            elif search_opt == 2:
                isbn = input("Enter the isbn Id of the book: ")
                library.search_book(isbn = isbn)
            elif search_opt == 3:
                author = input("Enter the author of the book: ")
                library.search_book(author = author)
            else:
                print("Enter a valid option")
        elif user_opt == 3:
            isbn = input("Enter the isbn Id of the book: ")
            user_id = input("Enter the user_id")
            library.borrow_book(isbn, user_id)
        elif user_opt == 4:
            isbn = input("Enter the isbn Id of the book: ")
            user_id = input("Enter the user_id")
            library.return_book(isbn, user_id)
        elif user_opt == 5:
            user_id = input("Enter the user_id: ")
            name = input("Enter the name of the user: ")
            email = input("Enter the email of the user: ")
            library.add_user(User(user_id, name, email))
        elif user_opt == 6:
            print("***********************************")
            print("1. Search user by user_id")
            print("2. Search user by name of the user")
            print("3. Search user by email of the user")
            print("***********************************")
            print()
            search_opt = get_valid_option()
            if search_opt == 1:
                user_id = input("Enter the user's user_id: ")
                library.search_user(user_id = user_id)
            elif search_opt == 2:
                name = input("Enter the user's name: ")
                library.search_user(name = name)
            elif search_opt == 3:
                email = input("Enter the user's email: ")
                library.search_user(email = email)
            else:
                print("Enter a valid option")
        elif user_opt == 7:
            user_id = input("Enter the user's user_id: ")
            print("***************")
            print("1. modify name")
            print("2. modify email")
            print("***************")
            print()
            modify_opt = get_valid_option()
            if modify_opt == 1:
                name = input("Enter the user's name: ")
                library.update_user(user_id, name = name)
            elif modify_opt == 2:
                email = input("Enter the user's email: ")
                library.update_user(user_id, email = email)
            else:
                print("Enter a valid option")
        elif user_opt == 8:
            user_is_running = False
        else:
            print("Enter a valid input")

def handle_admin_menu():
    admin_password = "admin@123"
    check_password = input("Enter the admin_password:" )
    print()
    if check_password == admin_password:
        admin_is_running = True
        while admin_is_running:
            print()
            print("******************")
            print("1. Add a book")
            print("2. Remove book")
            print("3. List users")
            print("4. Remove user")
            print("5. Exit admin menu")
            print("******************")
            print()
            admin_opt = get_valid_option()
            if admin_opt == 1:
                title = input("Enter the title of the book: ")
                author = input("Enter the author of the book: ")
                isbn = input("Enter the ISNB of the book: ")
                library.add_book(Book(title, author, isbn))
            elif admin_opt == 2:
                isbn = input("Enter the ISNB of the book")
                library.remove_book(isbn)
            elif admin_opt == 3:
                library.list_users()
            elif admin_opt == 4:
                user_id = input("Enter the user's user_id: ")
                library.delete_user(user_id)
            elif admin_opt == 5:
                admin_is_running = False
            else:
                print("Enter a valid option")
def main():
    print()
    print("**********************************")
    print("Wlecome to NK's Library management")
    print("**********************************")
    print()
    main_is_running = True
    while main_is_running:
        print("************")
        print("Who is this?")
        print("1. User")
        print("2. Admin")
        print("3. exit")
        print("*************")
        print()
        main_opt = get_valid_option()
        if main_opt == 1:
            handle_user_menu()
        elif main_opt == 2:
            handle_admin_menu()
        elif main_opt == 3:
            exit_opt = input("Do you want to quit? ('q' to quit): ").lower()
            if exit_opt == 'q':
                print("Thank you..")
                print()
                main_is_running = False
        else:
            print("Enter a valid option")

if __name__ == "__main__":
    main()