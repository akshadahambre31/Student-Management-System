# Student Management System

A beginner-friendly, menu-driven **Student Management System** built with Python.  
This project is designed as a simple command-line application for managing student records and is a good starter project for a GitHub portfolio.

## Project Description

The Student Management System helps users store and manage basic student information such as name, roll number, and marks. It runs in the terminal and uses a simple menu so users can add, view, search, update, and delete student records.

The project is intentionally kept simple and readable, making it ideal for beginners who are learning:
- Python functions
- Lists and dictionaries
- Loops and conditionals
- Input validation
- Basic project structure

> Note: Student records are stored in memory (a Python list). This means data is cleared when the program exits.

## Features

- **Add Student**  
  Add a student with name, roll number, and marks.

- **Prevent Duplicate Roll Numbers**  
  The program checks for existing roll numbers before adding a new student.

- **Display Students**  
  View all saved students along with their calculated grades.

- **Search Student**  
  Find a student by roll number.

- **Update Student**  
  Update a student's name and marks using their roll number.

- **Delete Student**  
  Remove a student record by roll number.

- **Calculate Grade**  
  Calculate a grade based on marks.

- **Calculate Percentage**  
  Calculate percentage from marks obtained and total marks.

- **Input Validation**  
  Handles invalid numeric input and checks for invalid values (like empty names, negative marks, or invalid roll numbers).

- **Beginner-Friendly Code**  
  Includes clear function names and comments for easy understanding.

## Grade Rules

- `90` or above: `A`
- `75–89`: `B`
- `60–74`: `C`
- `40–59`: `D`
- Below `40`: `Fail`

## Technologies Used

- **Python 3**
- **Python Standard Library only** (no external packages)

## Project Structure

```text
Student_Management_System/
├── main.py        # Menu-driven program (user interface in terminal)
├── students.py    # Core logic and student data functions
├── student.py     # Simple Student class example (beginner-friendly)
└── README.md      # Project documentation
```

## Installation Instructions

### 1. Prerequisites
- Install **Python 3.x** on your computer.
- You can check your Python version with:

```bash
python --version
```

### 2. Get the Project
If this project is on GitHub, clone it:

```bash
git clone <your-repository-url>
```

Or download the project folder to your computer.

### 3. Open the Project Folder
Navigate to the project directory:

```bash
cd Student_Management_System
```

(If your folder path is different, use that path instead.)

## How to Run the Project

Run the main program using:

```bash
python main.py
```

## Menu Options

After running the program, you will see:

```text
1. Add Student
2. Display Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Grade
7. Calculate Percentage
8. Exit
```

## Example Usage

1. Select `1` to add a student.
2. Enter name, roll number, and marks.
3. Select `2` to display all students.
4. Select `7` to calculate percentage (for example, 450 out of 500).
5. Select `8` to exit.

## Future Improvements (Optional)

- Save student records to a file (CSV/JSON)
- Load saved records when the program starts
- Add input limits for names/marks ranges by subject
- Add a GUI or web version

## Author

Created as a beginner-friendly Python portfolio project. You can customize this section with your name and GitHub profile link.
