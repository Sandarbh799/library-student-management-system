from models.library import Library
import os

def menu():
    library = Library()
    
    # Load students using absolute path
    students_file = os.path.join(library.data_dir, "students.csv")
    library.load_students(students_file)

    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. View Students")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            library.add_book(book_id, title, author)

        elif choice == "2":
            library.view_books()

        elif choice == "3":
            title = input("Enter title: ")
            library.search_book(title)

        elif choice == "4":
            library.view_students()

        elif choice == "5":
            book_id = input("Book ID: ")
            student_id = input("Student ID: ")
            library.issue_book(book_id, student_id)

        elif choice == "6":
            book_id = input("Book ID: ")
            library.return_book(book_id)

        elif choice == "7":
            print("👋 Exiting...")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()