from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# -----------------------------
# Book Model
# -----------------------------

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float


# -----------------------------
# In-Memory Database
# -----------------------------

books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "Rahul",
        "price": 500
    },
    {
        "id": 2,
        "title": "FastAPI Guide",
        "author": "Aman",
        "price": 700
    }
]


# -----------------------------
# GET ALL BOOKS
# -----------------------------

@app.get("/books", status_code=status.HTTP_200_OK)
def get_books():
    return books


# -----------------------------
# GET BOOK BY ID
# -----------------------------

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
def get_book(book_id: int):

    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book Not Found"
    )


# -----------------------------
# ADD NEW BOOK
# -----------------------------

@app.post("/books", status_code=status.HTTP_201_CREATED)
def add_book(book: Book):

    # Check duplicate ID
    for existing_book in books:
        if existing_book["id"] == book.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Book ID already exists"
            )

    books.append(book.model_dump())

    return {
        "message": "Book Added Successfully",
        "book": book
    }


# -----------------------------
# UPDATE BOOK
# -----------------------------

@app.put("/books/{book_id}", status_code=status.HTTP_200_OK)
def update_book(book_id: int, updated_book: Book):

    for index, book in enumerate(books):

        if book["id"] == book_id:

            books[index] = updated_book.model_dump()

            return {
                "message": "Book Updated Successfully",
                "book": updated_book
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book Not Found"
    )


# -----------------------------
# DELETE BOOK
# -----------------------------

@app.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
def delete_book(book_id: int):

    for book in books:

        if book["id"] == book_id:

            books.remove(book)

            return {
                "message": "Book Deleted Successfully"
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book Not Found"
    )