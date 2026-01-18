# 📝 Assignment 1

**Course:** Web Development with Python, Django & React – Batch 13

**Topic:** School Management System (Python OOP & File Handling)

---

## 📘 Project Overview

This project is a **Python console-based School Management System** created as part of **Assignment 1** of the *Web Development with Python, Django & React – Batch 13* course.

The objective of this assignment is to demonstrate a clear understanding of:

* Object-Oriented Programming (OOP)
* File Handling for data persistence
* Encapsulation using private variables
* Modular programming using multiple Python files

Student information is stored in a text file so that data is **not lost even after the program is closed**.

---

## 📂 Project Structure

```
school_management/
│
├── course.py        # Course class
├── student.py       # Student class and file handling logic
├── main.py          # Main program (user interaction)
└── students.txt     # Stores enrolled student data (auto-generated)
```

---

## 📌 Program Features & Requirements

The Python program implements the following:

### 1️⃣ Object-Oriented Design (OOP)

* `Student` class:

  * Student name
  * Roll number
  * Enrolled course list
  * Private password variable (Encapsulation)
* `Course` class:

  * Course name

---

### 2️⃣ File Handling (Data Persistence)

* Student enrollment data is saved in `students.txt`
* Uses Python’s built-in `open()` function
* File is opened in **append mode (`"a"`)**
* Data remains available even after restarting the program

---

### 3️⃣ Reading Data from File

* A function `show_all_students()` reads data from `students.txt`
* Displays all enrolled students line by line in the console

---

### 4️⃣ Encapsulation

* Student password is stored as a **private variable**
* Direct access is restricted
* Password can only be accessed using a **getter method**

---

### 5️⃣ User Input

* All data (student name, roll, password, course names) is taken using `input()`
* No hard-coded/static values are used

---

## ▶️ How to Run the Program

1. Open the project folder in **VS Code / PyCharm / any Python IDE**
2. Ensure **Python 3.x** is installed
3. Run the following command from the project directory:

```bash
python main.py
```

4. Enter the required student and course information when prompted

---

## 🧠 Learning Outcomes

Through this assignment, the following concepts were practiced:

* Python class creation and object usage
* Encapsulation using private variables
* File handling with read and write operations
* Separation of logic across multiple files
* User inputisonput handling with `input()`
* Writing clean, readable, beginner-friendly code

---

## 🚀 Author

**MD. Raisul Islam Niloy**


