#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        name = name.capitalize()
        self.name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(age)
        if self._height == height and self._age == age:
            print(f"Plant created: {self.name}: {self._height}cm, {self._age} days old")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def info(self) -> None:
        print(f"Current: {self.name}: {round(self._height, 2)}cm , {self._age} days old")


def ft_garden_security() -> None:
    print("=== Garden Secutiry System ===")
    rose = Plant("rose", 15.0, 10)
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-1)
    rose.set_age(-1)
    print()
    rose.info()

ft_garden_security()