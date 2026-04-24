# 📚 Library & Student Management System

## 📌 Description

A Python-based Library Management System built using Object-Oriented Programming (OOP).
This application allows users to manage books, handle student records, and perform issue/return operations with persistent storage using CSV files.

---

## 🚀 Features

* ➕ Add new books
* 📖 View all books
* 🔍 Search books by title
* 👨‍🎓 Load and view student data from CSV
* 📕 Issue books to students
* 🔁 Return books
* ✏️ Update book details
* 🗑 Delete books
* 💾 Automatic data persistence using CSV
* 🧾 Auto-create `books.csv` if not exists

---

## 🛠 Technologies Used

* Python
* CSV (File Handling)
* Object-Oriented Programming (OOP)

---

## 📁 Project Structure

```
library-student-management-system/
│
├── main.py
├── models/
│   ├── book.py
│   ├── student.py
│   └── library.py
│
├── data/
│   ├── students.csv
│   └── books.csv
│
├── README.md
└── .gitignore
```

---

## ▶️ How to Run

1. Clone the repository:

```
git clone https://github.com/your-username/library-student-management-system.git
```

2. Navigate to the project folder:

```
cd library-student-management-system
```

3. Run the application:

```
python main.py
```

---

## 🔄 Project Workflow

1. Program initializes and loads data from CSV files
2. Displays a menu-driven interface
3. User selects operations (Add, View, Issue, Return, etc.)
4. Data is updated in memory
5. Changes are saved back to CSV files

---

## ⚠️ Limitations

* Console-based (no GUI)
* Uses CSV instead of a database (not suitable for large-scale data)

---

## 🚀 Future Enhancements

* Add GUI using Tkinter
* Integrate database (MySQL)
* Add authentication (Admin/User)
* Improve search and filtering

---

## 👨‍💻 Author

Sandarbh Challawar