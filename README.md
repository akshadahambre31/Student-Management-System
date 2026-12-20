# Student Management System

A beginner-friendly Python project for managing student records from the command line.  
This project uses simple Python concepts like functions, lists, dictionaries, loops, and conditional statements.

## Project Overview

The Student Management System lets you:
- Add student details
- View all saved students
- Search for a student by roll number
- Update a student's name and marks
- Delete a student record
- Calculate a grade based on marks

Student records are stored in memory (in a Python list) while the program is running.

## Features

- **Add Student**: Save a student's name, roll number, and marks.
- **Display Students**: Show all student records with calculated grades.
- **Search Student**: Find a student using their roll number.
- **Update Student**: Change a student's name and marks using their roll number.
- **Delete Student**: Remove a student record using their roll number.
- **Calculate Grade**: Get a grade based on marks.
- **Simple Menu**: Easy-to-use text menu with a loop until exit.
- **Beginner-Friendly Code**: Clear function names and comments.

## Grade Rules

- `90` or above: `A`
- `75–89`: `B`
- `60–74`: `C`
- `40–59`: `D`
- Below `40`: `Fail`

## Folder Structure

```text
Student_Management_System/
├── main.py
├── students.py
├── student.py
└── README.md
```

## File Description

- `main.py`  
  The main program file. It shows the menu, takes user input, and calls the functions from `students.py`.

- `students.py`  
  Contains the core logic of the project. It stores student records in a list and includes functions to add, display, search, update, delete students, and calculate grades.

- `student.py`  
  Contains a simple `Student` class (from the initial project setup). It is kept as a beginner-friendly example of class-based student data storage.

- `README.md`  
  Project documentation with features, requirements, and instructions.

## Requirements

- Python 3.x installed on your system
- No external libraries required (uses only Python standard features)

## How to Run

1. Open a terminal or command prompt.
2. Go to the project folder:

```bash
cd "C:\Users\Akshada Hambre\Student_Management_System"
```

3. Run the program:

```bash
python main.py
```

## Menu Options

When you run the program, you will see:

```text
1. Add Student
2. Display Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Grade
7. Exit
```

## Example Usage

1. Choose `1` to add a student (name, roll number, marks).
2. Choose `2` to display all students.
3. Choose `3` to search by roll number.
4. Choose `4` to update a student's name and marks.
5. Choose `5` to delete a student by roll number.
6. Choose `6` to calculate a grade from marks.
7. Choose `7` to exit.

## Notes

- Data is not saved permanently. When the program closes, the list is cleared.
- Roll numbers should be unique for best results (the program checks for duplicates when adding).
- The code is intentionally simple so beginners can read and understand it easily.
