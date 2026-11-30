class Dog:
    def sound(self):
        return "Bark"

class Cat:
    def sound(self):
        return "Meow"

def animal_sound(obj):
    print(obj.sound())

animal_sound(Cat())
