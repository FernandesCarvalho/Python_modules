#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int,
                 grown: float) -> None:
        name = name.capitalize()
        self._name = name
        self._init_h = height
        self._height = height
        self._age = age
        self._grown = grown

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def grow(self) -> None:
        self._height = self._height + self._grown

    def age(self) -> None:
        self._age = self._age + 1

    def show_growth(self) -> None:
        for i in range(1, 8):
            print(f"=== Day {i} ===")
            self.grow()
            self.age()
            print(f"{self._name}: {round(self._height, 2)}cm, "
                  f"{self._age} days old")

    def total_growth(self) -> None:
        print(f"Growth this week: {round(self._height - self._init_h, 2)}cm")


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    plant = Plant("rose", 25.0, 30, 0.8)
    plant.show()
    plant.show_growth()
    plant.total_growth()


if __name__ == "__main__":
    ft_plant_growth()
