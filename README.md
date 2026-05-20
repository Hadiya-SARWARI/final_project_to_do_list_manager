# To-Do List Manager

## Project Description
This project is a Python command-line To-Do List Manager designed to help users create, manage, complete, and store tasks.

The application demonstrates:
- Object-Oriented Programming
- File Handling
- Functional Programming
- Testing
- Decorators
- Generators
- Regex Validation
- Modular Programming

---

# Features

- Add tasks
- Remove tasks
- Complete tasks
- Save tasks using JSON
- Save tasks using CSV
- View all tasks
- Filter high-priority tasks

---

# Project Structure

```text
TODO_LIST_MANAGER/
├── models/
├── services/
├── storage/
├── tests/
├── main.py
├── README.md
└── requirements.txt
```

---

# Class Design

## Task
Main task object containing:
- title
- description
- priority
- completion status

## PriorityTask
Inherited from Task.
Adds:
- deadline
- regex validation

## TaskManager
Handles:
- adding tasks
- removing tasks
- viewing tasks
- generators
- filtering

## FileHandler
Handles:
- JSON storage
- CSV storage
- file loading

---

# OOP Concepts Used

- Classes and Objects
- Encapsulation
- Inheritance
- Association
- Polymorphism

---

# Functional Programming

Used:
- lambda
- map
- filter

---

# Advanced Features

- Custom decorator (@log_action)
- Generator function
- Regex validation using re
- Unit testing using unittest

---

# Modules Used

- json
- csv
- os
- re
- unittest

---

# Team Responsibilities

Member 1:
- Models and Task Classes
- Task Management Logic

Member 2:
- File Handling and Storage
- Testing and CLI

---

# How to Run

```bash
python main.py
```

---

# How to Run Tests

```bash
python -m unittest tests/test_manager.py
```

---

# Quality Assurance

- PEP8 formatting
- Error handling
- Modular structure
- Unit testing
- Clean code organization