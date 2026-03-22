# 📚 Library Book Management System (FastAPI)

## 🚀 Project Overview
This project is a complete backend system built using FastAPI as part of the internship.

It simulates a real-world Library Management System where users can:
- View books
- Borrow books
- Return books
- Join waiting queue
- Search, filter, sort, and paginate data

---

## 🧠 Features Implemented

### ✅ Day 1 — GET APIs
- Home route
- Get all books
- Get book summary

### ✅ Day 2 — POST APIs with Pydantic
- Borrow book with validation
- Add new book

### ✅ Day 3 — Helper Functions
- find_book()
- calculate_due_date()
- filter_books_logic()

### ✅ Day 4 — CRUD Operations
- Add book
- Update book
- Delete book

### ✅ Day 5 — Multi-Step Workflow
- Borrow → Queue → Return system
- Auto assignment from queue

### ✅ Day 6 — Advanced APIs
- Search books
- Sort books
- Pagination
- Combined browsing logic

---

## 🔧 Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

---

## ▶️ How to Run the Project

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt