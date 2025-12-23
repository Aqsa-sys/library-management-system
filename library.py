class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

    def display_info(self):
        status = "Available" if self.is_available else "Issued"
        print(f"[{self.book_id}] {self.title} by {self.author} - {status}")

class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.issued_books = []

    def display_user(self): 
        print(f"user id: {self.user_id}, Name: {self.name}") 
        print("Issued Books:", self.issued_books)

class Library:
    def __init__(self):
        self.books = {}  
        self.users = {}   
    def add_book(self, book):
        self.books[book.book_id] = book
    def add_user(self, user):
        self.users[user.user_id] = user
    def issue_book(self, book_id, user_id):
        if book_id in self.books and user_id in self.users:    
            book = self.books[book_id]
            user = self.users[user_id]
            if book.is_available:
                book.is_available = False
                user.issued_books.append(book.title)
                print(f"Book '{book.title}' issued to {user.name}")
            else:
                print("Book is already issued")   
        else:
            print("Invalid Book or User Id ")   

    def return_book(self, book_id, user_id) :
        if book_id in self.books and user_id in self.users:
            book = self.books[book_id]  
            user = self.users[user_id]     
            if book.title in user.issued_books:
                book.is_available = True 
                user.issued_books.remove(book.title)
                print(f"Book '{book.title}' returned successfully")
            else:
                print("This user did not issued this book")    
        else:
            print("Invalid Book or User Id")

    def display_library(self):
        print("\n Library Books: ")  
        for book in self.books.values():
            book.display_info()  

if __name__ == "__main__":
    lib = Library()

    b1 = Book(101, "Python Basics", "Guido")
    b2 = Book(102, "OOP Concepts", "James")

    u1 = User(1, "Aqsa")

    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_user(u1)

    lib.issue_book(101, 1)
    lib.display_library()

    lib.return_book(101, 1)
    lib.display_library()

