from fastapi import FastAPI
app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Cơ Bản",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Lập Trình Java",
        "author": "Tran Thi B",
        "category": "programming",
        "year": 2021,
        "is_available": True
    },
    {
        "id": 3,
        "title": "HTML và CSS",
        "author": "Le Van C",
        "category": "web",
        "year": 2022,
        "is_available": False
    },
    {
        "id": 4,
        "title": "JavaScript Nâng Cao",
        "author": "Pham Thi D",
        "category": "web",
        "year": 2023,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Cơ Sở Dữ Liệu SQL",
        "author": "Hoang Van E",
        "category": "database",
        "year": 2024,
        "is_available": True
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True

}
]

@app.get("/books/statistics")
def books_statistics():
    value_book = [{
    "total_books": 0,
    "available_books": 0,
    "borrowed_books": 0
    }]
    for book in books:
        value_book[0]["total_books"] += 1
        if book["is_available"] == True:
            value_book[0]["available_books"] += 1
        elif book["is_available"] == False:
            value_book[0]["borrowed_books"] += 1
    return value_book

print(books_statistics())

@app.get("/books/categories")
def books_categories():
    categories = []
    for item in books:
        if item["category"] not in categories:
            categories.append(item["category"])
    return {
        "categories": categories
    }

print(books_categories())

@app.get("/books/latest")
def books_latest():

    books.sort(key = lambda book: book["year"])
    return books[-1]

print(books_latest())