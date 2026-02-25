# 🎓 Student Management System

Python + MySQL | CLI-Based CRUD Application

---

## 📌 Overview

A modular Student Management System built using **Core Python** and
**MySQL**.
The application performs full CRUD operations using Python Database
Connectivity (PDBC) with structured error handling and clean
architecture.

---

## 🚀 Features

- ➕ Add Student
- 📋 View All Students
- 🔎 Search Student by ID
- ✏ Update Student
- ❌ Delete Student
- 🛡 Exception Handling
- 🔐 Parameterized SQL Queries

---

## 🛠 Tech Stack

- Python 3
- MySQL
- mysql-connector-python
- SQL

---

## 🏗 Architecture

User (CLI)
↓
main.py → Input / Output
student_manager.py → Business Logic
db.py → Database Connection
↓
MySQL Database

## 📂 Project Structure

student_management/
│
├── db.py
├── student_manager.py
├── main.py
└── README.md

---

## ⚙️ Setup Instructions

### 1️⃣ Install Dependency

pip install mysql-connector-python

### 2️⃣ Create Database

```
CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students ( id INT PRIMARY KEY AUTO_INCREMENT, name
VARCHAR(100) NOT NULL, age INT, course VARCHAR(100), email VARCHAR(100)
);

```

### 3️⃣ Configure db.py

```
host="localhost"\
user="root"\
password="your_password"\
database="student_db"
```

### 4️⃣ Run Application

python main.py

---

## 🛡 Error Handling

- Database connection validation
- Input validation
- Safe SQL execution
- Proper resource cleanup

---

## 👨‍💻 Author

Harsh More\
M.Sc. Computer Science\
Aspiring Software Engineer
