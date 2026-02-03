from time import time
from functools import wraps

def time_decorator(func):
    pass

def logger_decorator(func):
    pass

class Book:
    def __init__(self, title, author, isbn):
        self.is_borrowed = False
        self.borrowed_by = None
        pass
    def __str__(self):
        pass

class User:
    def __init__(self, used_id, name, email):
        pass
    def __str__(self):
        pass

class Library():
    def __init__(self):
        self.books = []
        self.users = {}

    @logger_decorator
    def add_book(self, book):
        pass
    
    @time_decorator
    @logger_decorator
    def search_book(self, isbn):
        pass
    
    @time_decorator
    @logger_decorator
    def list_books(self):
        pass
    
    @logger_decorator
    def borrow_book(self,isbn,user_id):
        pass

    @logger_decorator
    def return_book(self,isbn,user_id):
        pass
    
    @logger_decorator
    def remove_book(self,isbn):
        pass

    @logger_decorator
    def add_user(self, user):
        pass
    
    @time_decorator
    @logger_decorator
    def search_user(self,isbn):
        pass
    
    @time_decorator
    @logger_decorator
    def list_users(self):
        pass
    
    @logger_decorator
    def modify_user(self,user_id,name = None,email = None):
        pass

    @logger_decorator
    def remove_user(self,user_id):
        pass

library = Library()

def get_valid_option():
    pass
        
def handle_user_menu():
    pass

def handle_admin_menu():
    pass
def main():
    pass

if __name__ == "__main__":
    main()