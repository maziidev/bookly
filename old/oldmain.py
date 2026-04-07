# from typing import Optional

# from fastapi import FastAPI, Header
# from pydantic import BaseModel


# class BookModel(BaseModel):
#     title: str
#     author: str
#     year: int

# app = FastAPI()


# @app.get("/")
# async def heatlh_check():
#     return {
#         "message": "Hello world"
#     }
# # path paramenters
# # @app.get("/greet/{name}")
# # async def greet(name: str) -> dict:
# #     return {
# #         "message": f"Hello {name}"
# #     }

# # query parameters
# # @app.get("/greet")
# # async def greet(name: str) -> dict:
# #     return {
# #         "message": f"Hello {name}"
# #     }


# # query and pathparameters
# # @app.get("/greet/{name}")
# # async def greet(name: str, age: int) -> dict:
# #     return {
# #  "message": f"Hello {name}",
# #         "age": age
# #     }

# # mking optional query parameters
# @app.get('/greet')
# async def greet_name(name: Optional[str] = "User", age: int = 0) -> dict:
#     return{
#         "message": f"Weclome back {name}",
#         "age": age
#     }

# @app.post('/create_book')
# async def create_book(book: BookModel) -> dict:
#     return{
#         "title": book.title,
#         "author": book.author,
#         "year": book.year
#     }
# # get all headers
# @app.get('/get_headers')
# async def get_headers(
#     accept:str = Header(None),
#     content_type: str = Header(None)
#     ) -> dict:
#     req_headers = {}
#     req_headers["Accept"] = accept
#     req_headers["Content-Type"] = content_type
#     return req_headers