from pydantic import BaseModel, ValidationError

class Car(BaseModel):
    year: int
    name: str
    
data = {"year": "2020", "name": "Toyota"}
car = Car(**data)
print(car)

try:
    Car(year="not-a-number", name="Honda")
except ValidationError as exc:
    print(exc.errors())