from dataclasses import dataclass

class PersonCls:
    def __init__(self, name: str, age: int):
        self.name = name
        if not isinstance(age, int):
            raise TypeError("Age must be an integer")
        self.age = age


@dataclass
class Person:
    name: str
    age: int

person_dict = {"name": "Alice", "age": 30}

print(person_dict["age"])

person2 = Person(name="Alice", age=30)

person3 = PersonCls(name="Bob", age="25")

print(person3)
