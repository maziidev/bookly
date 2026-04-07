

from fastapi import FastAPI

from src.books.routes import router as books_router

version = "v1"
app = FastAPI(
    title="Bookly API",
    description="Rest Api for a book management system",
    version=version
)

app.include_router(books_router, prefix=f'/api/{version}/books')