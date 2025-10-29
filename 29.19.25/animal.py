
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self, sound):
        return f"{self.name} the {self.species} says {sound}"
    

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed

    def make_sound(self):
        return super().make_sound("Woof!")
    
class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color

    def make_sound(self):
        return super().make_sound("Meow!")
    

dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", "Tabby")
print(dog.make_sound())
print(cat.make_sound())