#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        name = name.capitalize()
        self._name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(age)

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

    def grow(self, size: float) -> bool:
        return self.set_height(self._height + size)

    def age(self) -> bool:
        return self.set_age(self._age + 1)

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 2)}cm, "
              f"{self._age} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._namee = name
        self._color = color
        self.blooming = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self.blooming:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")

    def bloom(self) -> None:
        print(f"[asking the {self._namee} to bloom]")
        if not self.blooming:
            self.blooming = True


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk: float) -> None:
        super().__init__(name, height, age)
        self._namee = name
        self._trunk = float(trunk)

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self._namee} to produce shade]")
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self._trunk}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self._namee = name
        self._harvest_season = harvest_season.capitalize()
        self.nutri_val = 0.0

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self.nutri_val:g}")

    def grow(self, size: float) -> bool:
        if super().grow(size):
            self.nutri_val += 0.5
            return True
        return False

    def age(self) -> bool:
        if super().age():
            self.nutri_val += 0.5
            return True
        return False

    def time_lapsed(self, lapsed: int) -> None:
        print(f"[make {self._namee} grow and age for {lapsed}]")
        for _ in range(lapsed):
            self.age()
            self.grow(2.1)


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()
    rose.show()
    print()
    print("=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    oak.show()
    oak.produce_shade()
    print()
    print("=== Vegetable")
    tomato = Vegetable("tomato", 5.0, 10, "april")
    tomato.show()
    tomato.time_lapsed(20)
    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
