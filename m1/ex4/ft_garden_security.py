#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        name = name.capitalize()
        self._name = name
        self._height = 0.0
        self._age = 0
        height_valide = self.set_height(height)
        age_valide = self.set_age(age)
        if height_valide and age_valide:
            print(f"Plant created: {self._name}: {self._height}cm, "
                  f"{self._age} days old")

    def update_age(self, age: int) -> None:
        if self.set_age(age):
            print(f"Age updated: {age} days")

    def update_height(self, height: float) -> None:
        if self.set_height(height):
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return False

        self._age = age
        return True

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return False

        self._height = float(height)
        return True

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def info(self) -> None:
        print(f"Current state: {self._name}: {self._height}cm, "
              f"{self._age} days old")


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    rose = Plant("rose", -1, 10)
    print()
    rose.info()
    rose.update_height(25)
    rose.update_age(30)
    print()
    rose.update_height(-1)
    rose.update_age(-1)
    print()
    rose.info()


if __name__ == "__main__":
    ft_garden_security()
