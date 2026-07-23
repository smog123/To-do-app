# 📝 To-Do List Manager

A simple command-line **To-Do List Manager** built with Python. This application allows users to manage their daily tasks by adding, viewing, deleting, searching, marking tasks as completed, saving tasks to a file, and loading saved tasks.

## 📌 Features

- 📋 View all tasks
- ➕ Add new tasks
- ❌ Remove tasks
- ✅ Mark tasks as completed
- 💾 Save tasks to a text file
- 📊 Count total, completed, and pending tasks
- 🔍 Search for a task
- 📂 Load saved tasks from a file
- 🚪 Exit the application

## 🛠️ Technologies Used

- Python 3
- Lists
- Dictionaries
- Functions
- Loops
- Conditionals
- File Handling (`open`, `read`, `write`)
- Exception Handling (`try` / `except`)

## 📂 Project Structure

```
Todo-List-Manager/
│
├── todo.py          # Main application
├── Todo.txt         # Saved tasks (generated after saving)
└── README.md
```

## 🚀 How to Run

1. Make sure Python 3 is installed.
2. Clone this repository or download the source code.
3. Open a terminal in the project folder.
4. Run the program:

```bash
python3 todo.py
```

## 📋 Menu

```
====== TO-DO LIST ======

1. View Tasks
2. Add Task
3. Remove Task
4. Mark Task as Completed
5. Save Tasks
6. Count Task
7. Search Task
8. Load Task
9. Exit
```

## 💡 Example

### Add a Task

```
Enter a new task:
> Study Python

Task added successfully
```

### View Tasks

```
========== TO-DO TASKS ==========

1. Study Python ✗
2. Build Portfolio ✓
```

### Mark a Task as Completed

```
Enter a number:
> 1

Task marked as completed ✓
```

## 📁 File Format

Tasks are saved in `Todo.txt`.

Example:

```
====================
Task : Study Python
Completed : True

====================
Task : Build Portfolio
Completed : False
```

## 📚 Concepts Practiced

This project demonstrates understanding of:

- Functions
- Lists
- Dictionaries
- CRUD (Create, Read, Update, Delete) operations
- Searching through lists
- Boolean values
- Loops (`for`)
- Input validation
- File handling
- Exception handling
- Building menu-driven console applications

## 🔮 Future Improvements

- Edit existing tasks
- Set task priorities
- Add due dates
- Store data using JSON instead of plain text
- Automatically load tasks when the program starts
- Add task categories
- Sort tasks by completion status
- Use Object-Oriented Programming (OOP)

## 👨‍💻 Author

**Oluwasegun**

Built as part of my Python programming journey while learning problem-solving, file handling, and data structures through hands-on projects.
