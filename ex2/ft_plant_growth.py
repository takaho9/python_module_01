class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
    ) -> None:
        self._name = name
        self._height = height
        self._age = age

    @property
    def height(self) -> float:
        return self._height

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def grow(self, amount: float) -> None:
        self._height = round(self._height + amount, 1)

    def age(self, days: int) -> None:
        self._age += days


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    rose.show()
    pre_height = rose.height
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.age(1)
        rose.grow(0.8)
        rose.show()
    print(f"Growth this week: {round(rose.height - pre_height, 1)}cm")
