from typing import Optional

from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from starlette import status

app = FastAPI()

class Book:

    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int

    def __init__(self, id, title, author, description, rating, published_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date

class BookRequest(BaseModel):
    
    id: Optional[int] = Field(description='ID is not needed on create', default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_date: int = Field(gt=1999, lt=2026)
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new Book",
                "author": "codingwithroby",
                "description": "A new description of a book",
                "rating": 3,
                "published_date": 2010,
            }
        }
    }

BOOKS = [
    Book(1, 'Computer Science', 'Aashir', 'Best book ever', 5, 2012),
    Book(2, 'FastAPI', 'Codding with ruby', 'Fast Book', 3, 2014),
    Book(3, 'Mathematics', 'John Doe', 'Great book', 3, 2015),
    Book(4, 'History', 'Jack', 'Good one', 4, 2012),
]



@app.get("/books", status_code=status.HTTP_200_OK)
def read_all_books():
    return BOOKS

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail='Item not found')
        
@app.get("/books/", status_code=status.HTTP_200_OK)
def read_book_by_rating(book_rating: int = Query(gt=0, lt=6)):
    books = []
    for book in BOOKS:
        if book.rating == book_rating:
            books.append(book)
    return books

@app.get("/books/published_date/", status_code=status.HTTP_200_OK)
def read_book_by_published_date(published_date: int = Query(gt=1999, lt=2026)):
    books = []
    for book in BOOKS:
        if book.published_date == published_date:
            books.append(book)
    return books

@app.post("/create_book", status_code=status.HTTP_201_CREATED)
def create_book(book_request: BookRequest):
    new_book = Book(**book_request.dict())
    BOOKS.append(generate_book_id(new_book))

@app.put("/books/update_book", status_code=status.HTTP_204_NO_CONTENT)
def update_book(book_request: BookRequest):
    book_changed = False
    for i in range(len(BOOKS)):
        if book_request.id == BOOKS[i].id:
            BOOKS[i] = book_request
            book_changed = True
    
    if not book_changed:
        raise HTTPException(status_code=404, detail='Item not found')

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int = Path(gt=0)):
    book_changed = False
    for i in range(len(BOOKS)):
        if book_id == BOOKS[i].id:
            BOOKS.pop(i)
            book_changed = True
            break

    if not book_changed:
        raise HTTPException(status_code=404, detail='Item not found')




def generate_book_id(book: Book):
    book.id = 1 if len(BOOKS) <= 0 else BOOKS[-1].id + 1
    return book