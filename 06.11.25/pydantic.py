from pydantic import BaseModel, Field

class Person(BaseModel):
    name: str
    age: int
    phone_number: str | None = Field(default=None, alias="phoneNumber", min_length=7, max_length=15)

person1 = Person(name="Alice", age=30)
person2 = Person(name="Bob", age="25")

person_data = {"name": "Charlie", "age": 40, "phoneNumber": "123"}

try:
    person3 = Person(**person_data)
    print(person3)
except ValueError as e:
    print("Error:", e)