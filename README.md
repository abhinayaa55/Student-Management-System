# Student Management System

**Program:** Week 2 Python Mini Project  
**Internship:** Skill Nexis  
**Language:** Python 3  
**Storage:** CSV

## Project Overview
A menu-driven Python application for storing and managing student details: roll number, name, and marks.

## Problem
Manual student-record management can make adding, finding, and removing information inconvenient. This program provides simple record operations and saves changes permanently in a CSV file.

## Features
- Add student records
- Search by roll number
- Delete student records
- Display all students
- Store records permanently in `data/students.csv`
- Validate duplicate roll numbers and marks from 0 to 100

## Project Structure
```text
Student_Management_System/
├── main.py
├── README.md
├── .gitignore
├── data/
│   └── students.csv
└── docs/
    └── PROJECT_NOTES.md
```

## Requirements
- Python 3
- No external packages required

## Run
Open this folder in VS Code, open the terminal, and run:
```bash
python main.py
```
If needed, use `python3 main.py`.

## Usage
Select an option from the menu:
1. Add Student
2. Search Student
3. Delete Student
4. Display All Students
5. Exit

The CSV file is created automatically if it does not exist. Data remains saved after the program closes.

## Sample CSV format
```csv
roll_number,name,marks
CSE001,Ananya,87
CSE002,Rahul,91
```

## Learning Outcomes
- Python functions, loops, and conditional statements
- Lists and dictionaries
- CSV reading and writing
- Input validation
- Basic CRUD-style record management

## Future Scope
- Update student details
- Sort records by name or marks
- Add a graphical user interface

## Author
Add your name and course details before publishing.
