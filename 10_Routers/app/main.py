from fastapi import FastAPI
from app.routers import user

app = FastAPI()

app.include_router(user.router)

# users_list = [
#     {"id": 1, "name": "Eduardo"},
#     {"id": 2, "name": "Juan"}
# ]

# @app.get("/users")
# async def get_users():
#     return users_list
