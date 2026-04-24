from models.books import Book
from models.students import Student
import csv
import os

class Library:
    def __init__(self):
        self.books = []
        self.students = []
        self.issued_books = {}
        
        # Get the directory where this script is located
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.data_dir = os.path.join(self.base_dir, "data")

        self.ensure_books_file()
        self.load_books()          

    # ---------------- FILE SETUP ----------------
    def ensure_books_file(self):
        os.makedirs(self.data_dir, exist_ok=True)
        
        books_file = os.path.join(self.data_dir, "books.csv")
        if not os.path.exists(books_file):
            try:
                with open(books_file, "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(["book_id", "title", "author", "is_issued"])
                print(f"Books CSV file created at: {books_file}")
            except Exception as e:
                print(f"Error creating books file: {e}")

    # ---------------- LOAD & SAVE ----------------
    def load_books(self):
        books_file = os.path.join(self.data_dir, "books.csv")
        try:
            with open(books_file, "r") as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if len(row) >= 4:
                        book = Book(row[0], row[1], row[2])
                        book.is_issued = row[3] == "True"
                        self.books.append(book)
        except Exception as e:
            print(f"Error loading books: {e}")

    def save_books(self):
        books_file = os.path.join(self.data_dir, "books.csv")
        try:
            with open(books_file, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["book_id", "title", "author", "is_issued"])
                for book in self.books:
                    writer.writerow([
                        book.book_id,
                        book.title,
                        book.author,
                        book.is_issued
                    ])
            print(f"Books saved to: {books_file}")
        except Exception as e:
            print(f"Error saving books: {e}")

    # ---------------- BOOK METHODS ----------------
    def add_book(self, book_id, title, author):
        for book in self.books:
            if book.book_id == book_id:
                print("Book ID already exists")
                return

        book = Book(book_id, title, author)
        self.books.append(book)
        self.save_books()
        print("Book added successfully")

    def view_books(self):
        if not self.books:
            print("No books available")
        for book in self.books:
            print(book)

    def search_book(self, title):
        found = False
        for book in self.books:
            if book.title.lower() == title.lower():
                print("Found:", book)
                found = True
        if not found:
            print("Book not found")

    def delete_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                self.books.remove(book)
                self.save_books()
                print("Book deleted")
                return
        print("Book not found")

    def update_book(self, book_id, new_title, new_author):
        for book in self.books:
            if book.book_id == book_id:
                book.title = new_title
                book.author = new_author
                self.save_books()
                print("Book updated")
                return
        print("Book not found")

    # ---------------- STUDENT METHODS ----------------
    def load_students(self, file_path):
        try:
            with open(file_path, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) >= 2:
                        student = Student(row[0], row[1])
                        self.students.append(student)
            print("Students loaded successfully")
        except FileNotFoundError:
            print("students.csv file not found")

    def view_students(self):
        if not self.students:
            print("No students available")
            return
        for student in self.students:
            print(student)

    # ---------------- ISSUE/RETURN METHODS ----------------
    def issue_book(self, book_id, student_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_issued:
                    book.is_issued = True
                    self.issued_books[book_id] = student_id
                    self.save_books()
                    print("Book issued successfully")
                    return
                else:
                    print("Book already issued")
                    return
        print("Book not found")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.is_issued:
                    book.is_issued = False
                    self.issued_books.pop(book_id, None)
                    self.save_books()
                    print("Book returned successfully")
                    return
                else:
                    print("Book was not issued")
                    return
        print("Book not found")