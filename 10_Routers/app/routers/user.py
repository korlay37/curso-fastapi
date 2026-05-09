from fastapi import APIRouter, Depends
from app.core import dependencies

router = APIRouter(
    prefix="/users",
    tags=["USERS"],
    dependencies=[Depends(dependencies.log_request)],
    responses={404: {"Description": "Not found"}}
)

users_list = [
    {"id": 1, "name": "Eduardo"},
    {"id": 2, "name": "Juan"}
]

@router.get("/", tags=["Get all"])
async def get_users():
    return users_list

@router.get("/{user_id}")
async def get_user(user_id: int):
    return next((user for user in users_list if user["id"] == user_id), {"error": "user not found"})
