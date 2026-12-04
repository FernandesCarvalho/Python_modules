#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        name = name.capitalize()
        self.name = name
        self.heig = height
        self.age = age


def ft_garden_security() -> None: