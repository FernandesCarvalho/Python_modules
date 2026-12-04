#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        name = name.capitalize()
        self.name = name
        self.heig = height
        self.age = age

    def show(self) -> None:
        print(f"Created: {self.name}: {self.heig}cm, {self.age} days old")


plants = [
    Plant("rose", 25.0, 30),
    Plant("oak", 200.0, 365),
    Plant("cactus", 5.0, 90),
    Plant("sunflower", 80.0, 45),
    Plant("fern", 15.0, 120)
]


def ft_plant_factory() -> None:
    print("=== Plant Factory Output ===")
    for plant in plants:
        plant.show()


if __name__ == "__main__":
    ft_plant_factory()
