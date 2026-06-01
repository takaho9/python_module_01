class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
    ) -> None:
        self.name = name
        self._height = height
        self._age = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(self._height)}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {round(self._age)} days")

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")

    def grow(self, amount: float) -> None:
        self._height = round(self._height + amount, 1)

    def age(self, days: int) -> None:
        self._age += days


if __name__ == "__main__":
    rose = Plant("Rose", 15.0, 10)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    rose.show()
    print("")
    rose.set_height(25.0)
    rose.set_age(30)
    print("")
    rose.set_height(-1)
    rose.set_age(-1)
    print("")
    print("Current state: ", end="")
    rose.show()
