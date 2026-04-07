from typing import List

from fastapi import APIRouter, HTTPException, status

from src.books.book_db import books
from src.books.schema import Book, BookUpdateModel

router = APIRouter()

@router.get('/', response_model=List[Book], status_code=status.HTTP_200_OK)
async def get_all_books():
    return books

@router.post('/', status_code=status.HTTP_201_CREATED)
async def add_book(book: Book) -> dict:
    new_book = book.model_dump()
    books.append(new_book)
    return new_book

@router.get('/{book_id}')
async def get_book_id(book_id: int) -> dict:
    for book in books:
        if book['id'] == book_id:
            return book
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail= "Book not Found")

@router.patch('/{book_id}', status_code=status.HTTP_200_OK)
async def update_book(book_id: int, book_update: BookUpdateModel) -> dict:
    for book in books:
        if book['id'] == book_id:
            book['title'] = book_update.title
            book['author'] = book_update.author
            book['publisher'] = book_update.publisher
            book['page_count'] = book_update.page_count
            book['language'] = book_update.language

            return book

    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail= "Book not Found")


@router.delete('/{book_id}', status_code=status.HTTP_200_OK)
async def delete_book(book_id: int) -> dict:
    for book in books:
        if book['id'] == book_id:
            books.remove(book)
            return {
                "message": f"Book with id {book_id} has been deleted"
            }
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail= "Book not Found")
