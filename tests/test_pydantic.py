from pydantic import BaseModel, ValidationError


class User(BaseModel):
    name: str
    age: int


data = {"name": "Dara", "age": "20"}
user = User(**data)
print(user)
print(type(user.age))

try:
    User(name="Dara", age="not-a-number")
except ValidationError as exc:
    print(exc.errors())