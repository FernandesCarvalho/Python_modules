#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int,
                 grown: float) -> None:
        name = name.capitalize()
        self.name = name
        self.init_h = height
        self.height = height
        self.age = age
        self.grown = grown

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow_height(self) -> None:
        self.height = self.height + self.grown

    def grow_age(self) -> None:
        self.age = self.age + 1

    def show_growth(self):
        for i in range(1, 8):
            print(f"=== Day {i} ===")
            self.grow_height()
            self.grow_age()
            print(f"{self.name}: {round(self.height, 2)}cm, {self.age} days old")

    def total_growth(self):
        print(f"Growth this week: {round(self.height - self.init_h, 2)}cm")


def ft_plant_growth() -> None:
    print(f"=== Garden Plant Growth ===")
    plant = Plant("rose", 25.0, 30, 0.8)
    plant.show()
    plant.show_growth()
    plant.total_growth()


if __name__ == "__main__":
    ft_plant_growth()
