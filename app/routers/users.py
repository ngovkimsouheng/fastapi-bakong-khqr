from fastapi import APIRouter, HTTPException, Response, status

from app.schemas.user import UserCreate, UserUpdate, UserResponse

router = APIRouter()

# Temporary storage
users_db = {
    1: {
        "id": 1,
        "name": "Dara",
        "email": "dara@gmail.com",
        "password": "123456"
    }
}


# GET - Retrieve all users
@router.get("/", response_model=list[UserResponse])
def get_users():
    return list(users_db.values())


# GET - Retrieve user by ID
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    user = users_db.get(user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# POST - Create new user
@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(user: UserCreate):
    new_id = max(users_db.keys(), default=0) + 1

    new_user = {
        "id": new_id,
        **user.model_dump()
    }

    users_db[new_id] = new_user

    return new_user


# PUT - Replace entire user data
@router.put("/{user_id}", response_model=UserResponse)
def replace_user(user_id: int, user: UserCreate):
    if user_id not in users_db:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    updated_user = {
        "id": user_id,
        **user.model_dump()
    }

    users_db[user_id] = updated_user

    return updated_user


# PATCH - Partially update user data
@router.patch("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate):
    existing_user = users_db.get(user_id)

    if not existing_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    update_data = user.model_dump(exclude_unset=True)

    updated_user = {
        **existing_user,
        **update_data
    }

    users_db[user_id] = updated_user

    return updated_user


# DELETE - Remove user
@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    del users_db[user_id]

    return Response(status_code=status.HTTP_204_NO_CONTENT)