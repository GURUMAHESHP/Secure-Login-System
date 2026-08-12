# 🔐 Secure Login System

A secure web-based authentication system developed using **Python, Flask, SQLite, and bcrypt**.

This project provides user registration, secure password hashing, login authentication, session management, input validation, and a protected dashboard.

---

## 📌 Project Overview

The **Secure Login System** is designed to demonstrate the implementation of common web application security practices.

Users can:

- Create a new account
- Register with a valid username and email
- Create a strong password
- Login securely using their registered credentials
- Access a protected dashboard after authentication
- Logout and terminate their session

Passwords are never stored as plain text. They are securely hashed using **bcrypt** before being stored in the SQLite database.

---

## 🚀 Key Features

### 👤 User Registration

- Username validation
- Email validation
- Password strength validation
- Password confirmation
- Duplicate username detection
- Duplicate email detection

### 🔑 Secure Password Storage

Passwords are protected using **bcrypt hashing**.

The original password is never stored directly in the database.

### 🛡️ Secure Login

- Email and password authentication
- Secure bcrypt password verification
- Generic error message for invalid credentials
- Session creation after successful authentication

### 🔒 Session Management

Flask sessions are used to maintain authenticated users.

Protected pages cannot be accessed without logging in.

### 🚪 Logout

Users can securely log out by clearing the active session.

### 🗄️ SQLite Database

User information is stored using SQLite and Flask-SQLAlchemy.

### ⚠️ Input Validation

The system validates:

- Username
- Email address
- Password strength
- Password confirmation
- Required fields

### ❌ Custom 404 Page

A custom 404 error page is included for invalid routes.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Flask | Web application framework |
| Flask-SQLAlchemy | Database integration |
| SQLite | Database |
| bcrypt | Password hashing |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| JavaScript | Client-side functionality |

---

## 📂 Project Structure

```text
Secure-Login-System/
│
├── app.py
├── auth.py
├── database.py
├── models.py
├── requirements.txt
├── README.md
│
├── database/
│   └── users.db
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── 404.html
    ├── dashboard.html
    ├── login.html
    └── register.html
