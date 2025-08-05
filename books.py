from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {'title': 'Title One', 'author': 'Auhtor One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Auhtor Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Auhtor Two', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Auhtor Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Auhtor Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Auhtor Six', 'category': 'math'}
]

@app.get("/books")
async def index():
    return BOOKS

@app.get("/books/")
async def filter_by_auhtor(author: str):
    records = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            records.append(book)
    return records

@app.post("/books/create")
def create_book(new_book = Body()):
    BOOKS.append(new_book)

@app.put("/books/update")
def create_book(updated_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book

@app.delete("/books/delete/{book_title}")
def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break
