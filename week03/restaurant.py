class Restaurant:
    def __init__(self, name: str, cuisine: str) -> None:
        self.name = name
        self.cuisine = cuisine
        self.served = 0

    def describe(self) -> str:
        return f"{self.name}: {self.cuisine} кухня"

    def open(self) -> str:
        return f"{self.name} відчинено!"

    def set_served(self, n: int) -> None:
        self.served = n

    def add_served(self, n: int) -> None:
        self.served += n


if __name__ == "__main__":
    r = Restaurant("Пузата хата", "українська")
    assert r.describe() == "Пузата хата: українська кухня"
    assert r.open() == "Пузата хата відчинено!"

    assert r.served == 0
    r.set_served(10)
    assert r.served == 10
    r.add_served(5)
    assert r.served == 15

    print("✅ Restaurant працює")
