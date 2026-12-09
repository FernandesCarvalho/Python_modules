#!/usr/bin/python3

class Plant:
    class Statistics:
        def __init__(self, name: str) -> None:
            self._name = name
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def register_grow(self) -> None:
            self._grow_calls += 1

        def register_age(self) -> None:
            self._age_calls += 1

        def register_show(self) -> None:
            self._show_calls += 1

        def show(self) -> None:
            print(f"[statistics for {self._name}]")
            print(f"Stats: {self._grow_calls} grow, {self._age_calls} age, {self._show_calls} show")


    def __init__(self, name: str, height: float, age: int, growth: float) -> None:
        name = name.capitalize()
        self._name = name
        self._height = 0.0
        self._age = 0
        self._growth = growth
        self.set_height(height)
        self.set_age(age)
        self._stats = self.Statistics(self._name)

    def age(self) -> None:
        self._height += self._growth
        self._stats.register_age

    def grow(self) -> None:
        self._age += 1
        self._stats.register_grow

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

    def show(self) -> None:
        self._stats.register_show()
        print(f"{self._name}: {round(self._height, 2)}cm, {self._age} days old")

    def show_stats(self) -> None:
        self._stats.show()

    @staticmethod
    def check_age(age: int) -> bool:
        return age > 365

    @classmethod
    def create_default(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self.namee = name
        self._color = color
        self.blooming = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self.blooming == False:
            print(f" {self._name} has not bloomed yet")
        else:
            print(f" {self._name} is blooming beautifully!")

    def bloom(self) -> None:
        print(f"[asking the {self.namee} to bloom]")
        if self.blooming == False:
            self.blooming = True
            return
        self.blooming = False


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunk: float, growth: float):
        super().__init__(name, height, age, growth)
        self._namee = name
        self._trunk = float(trunk)

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self._namee} to produce shade]")
        print(f"Tree {self._name} now produces a shade of {self._height}cm long and {self._trunk}cm wide.")


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}")
    print()
    print("=== Flower")
    rose = Flower("rose", 15.0, 10, "red", 8.0)
    rose.show()
    rose.show_stats()
    rose.bloom()
    rose.show()
    rose.show_stats()
    oak = Tree("oak", 200, 365, 5, 0)
    oak.show()
    oak.show_stats()
    oak.produce_shade()
    

    print()
    print("=== Anonymous")
    anonymous = Plant.create_default()
    anonymous.show()


if __name__ == "__main__":
    ft_garden_analytics()