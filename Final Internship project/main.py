from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI()

# ---------------- DATA ----------------
books = [
    {"id": 1, "title": "Python Basics", "author": "John", "genre": "Tech", "is_available": True},
    {"id": 2, "title": "AI World", "author": "Smith", "genre": "Science", "is_available": True},
    {"id": 3, "title": "History of India", "author": "Ravi", "genre": "History", "is_available": True},
    {"id": 4, "title": "Data Science", "author": "Anita", "genre": "Tech", "is_available": True},
]

queue = []
borrow_records = []
record_counter = 1

# ---------------- MODELS ----------------
class BorrowRequest(BaseModel):
    member_name: str = Field(..., min_length=2)
    book_id: int = Field(..., gt=0)
    borrow_days: int = Field(..., gt=0, le=30)
    member_id: str = Field(..., min_length=4)

class NewBook(BaseModel):
    title: str = Field(..., min_length=2)
    author: str = Field(..., min_length=2)
    genre: str = Field(..., min_length=2)
    is_available: bool = True

# ---------------- HELPERS ----------------
def find_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None

def calculate_due_date(days):
    return f"Return by Day {15 + days}"

def filter_books_logic(genre=None, author=None, is_available=None):
    result = books

    if genre is not None:
        result = [b for b in result if b["genre"].lower() == genre.lower()]

    if author is not None:
        result = [b for b in result if b["author"].lower() == author.lower()]

    if is_available is not None:
        result = [b for b in result if b["is_available"] == is_available]

    return result

# ---------------- BASIC ----------------
@app.get("/")
def home():
    return {"message": "Welcome to City Public Library"}

@app.get("/books")
def get_books():
    return {"total": len(books), "books": books}

@app.get("/books/summary")
def summary():
    total = len(books)
    available = sum(1 for b in books if b["is_available"])
    return {"total": total, "available": available, "borrowed": total - available}

# ---------------- FILTER ----------------
@app.get("/books/filter")
def filter_books(
        genre: str = Query(None),
        author: str = Query(None),
        is_available: bool = Query(None)
):
    result = filter_books_logic(genre, author, is_available)
    return {"total": len(result), "books": result}

# ---------------- SEARCH ----------------
@app.get("/books/search")
def search_books(keyword: str):
    result = [
        b for b in books
        if keyword.lower() in b["title"].lower()
           or keyword.lower() in b["author"].lower()
    ]
    return {"total": len(result), "books": result}

# ---------------- SORT ----------------
@app.get("/books/sort")
def sort_books(sort_by: str = "title", order: str = "asc"):
    reverse = order == "desc"
    return {"books": sorted(books, key=lambda x: x[sort_by], reverse=reverse)}

# ---------------- PAGINATION ----------------
@app.get("/books/page")
def paginate(page: int = 1, limit: int = 2):
    start = (page - 1) * limit
    end = start + limit
    return {"books": books[start:end]}

# ---------------- CRUD ----------------
@app.post("/books")
def add_book(book: NewBook):
    new_book = {
        "id": len(books) + 1,
        **book.dict()
    }
    books.append(new_book)
    return new_book

@app.put("/books/{book_id}")
def update_book(book_id: int, genre: str = None, is_available: bool = None):
    book = find_book(book_id)
    if not book:
        return {"error": "Not found"}

    if genre:
        book["genre"] = genre
    if is_available is not None:
        book["is_available"] = is_available

    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    book = find_book(book_id)
    if not book:
        return {"error": "Not found"}
    books.remove(book)
    return {"message": "Deleted"}

# ---------------- BORROW ----------------
@app.post("/borrow")
def borrow_book(request: BorrowRequest):
    global record_counter

    book = find_book(request.book_id)

    if not book:
        return {"error": "Book not found"}

    if not book["is_available"]:
        return {"error": "Already borrowed"}

    book["is_available"] = False

    record = {
        "record_id": record_counter,
        "member_name": request.member_name,
        "book_id": request.book_id,
        "due_date": calculate_due_date(request.borrow_days)
    }

    borrow_records.append(record)
    record_counter += 1

    return record

# ---------------- QUEUE ----------------
@app.post("/queue/add")
def add_to_queue(member_name: str, book_id: int):
    queue.append({"member_name": member_name, "book_id": book_id})
    return {"message": "Added to queue"}

@app.get("/queue")
def view_queue():
    return queue

# ---------------- RETURN ----------------
@app.post("/return/{book_id}")
def return_book(book_id: int):
    book = find_book(book_id)
    if not book:
        return {"error": "Not found"}

    book["is_available"] = True

    for person in queue:
        if person["book_id"] == book_id:
            book["is_available"] = False
            queue.remove(person)
            return {"message": f"Assigned to {person['member_name']}"}

    return {"message": "Returned"}