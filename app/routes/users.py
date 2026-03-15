from fastapi import APIRouter, HTTPException, status
from app.database import users_db
from app.schemas import UserCreate, UserPut, UserPatch

router = APIRouter(prefix="/users", tags=["Users"])


def find_user_index(user_id: int) -> int:
    for i, user in enumerate(users_db):
        if user["id"] == user_id:
            return i
    return -1


@router.get("/", status_code=status.HTTP_200_OK)
def get_all_users():
    return {
        "message": "Users retrieved successfully",
        "data": users_db
    }


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    new_id = max([u["id"] for u in users_db], default=0) + 1

    new_user = {
        "id": new_id,
        "name": user.name,
        "email": user.email
    }

    users_db.append(new_user)

    return {
        "message": "User created successfully",
        "data": new_user
    }


@router.put("/{user_id}", status_code=status.HTTP_200_OK)
def replace_user(user_id: int, user: UserPut):
    index = find_user_index(user_id)

    if index == -1:
        raise HTTPException(status_code=404, detail="User not found")

    updated_user = {
        "id": user_id,
        "name": user.name,
        "email": user.email
    }

    users_db[index] = updated_user

    return {
        "message": "User fully updated successfully",
        "data": updated_user
    }


@router.patch("/{user_id}", status_code=status.HTTP_200_OK)
def patch_user(user_id: int, user_updates: UserPatch):
    index = find_user_index(user_id)

    if index == -1:
        raise HTTPException(status_code=404, detail="User not found")

    stored_user = users_db[index]

    if user_updates.name is not None:
        stored_user["name"] = user_updates.name

    if user_updates.email is not None:
        stored_user["email"] = user_updates.email

    users_db[index] = stored_user

    return {
        "message": "User partially updated successfully",
        "data": stored_user
    }


@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: int):
    index = find_user_index(user_id)

    if index == -1:
        raise HTTPException(status_code=404, detail="User not found")

    deleted_user = users_db.pop(index)

    return {
        "message": "User deleted successfully",
        "data": deleted_user
    }