# Animal classes
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Cow:
    def speak(self):
        return "Moo!"

# Factory class
class AnimalFactory:
    @staticmethod
    def get_animal(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        elif animal_type == "cow":
            return Cow()
        else:
            return None


animal1 = AnimalFactory.get_animal("dog")
print(animal1.speak())  # Woof!

animal2 = AnimalFactory.get_animal("cat")
print(animal2.speak())  # Meow!
