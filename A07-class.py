class MyClass:
    pass


class Dog:
    # instance attribute
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed


# instantiate the Dog class
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Beagle")
# Or with named arguments (clearer)
dog3 = Dog(name="Charlie", breed="Poodle")

# access the instance attributes
print(dog1.name)
print(dog2.breed)
print(dog3.breed)
