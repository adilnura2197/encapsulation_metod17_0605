class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def sleep(self):
        print("Sleeping...")


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self._color = color

    def meow(self):
        print("Meow")

    def sleep(self):
        print("Sleeping...")


c1 = Cat("Momiq", 2, "white")

c1.meow()
c1.sleep()
