# Тиждень 2: словники, while, функції (твої фінальні версії з чату, без змін)

python_dict = {
    "str": "звичайний текст у лапках",
    "int": "числа без дробової частини",
    "float": "числа з крапкою",
    "bool": "логічне значення: правда або брехня",
    "list": "впорядкований набір елементів у квадратних дужках, який можна змінювати",
}


def print_dict(dictionary: dict[str, str]) -> None:
    for word, description in dictionary.items():
        print(f"{word}: {description}\n")


def group_by_city(users: list[dict]) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for user in users:
        city = user["city"]
        name = user["name"]
        if city in groups:
            groups[city].append(name)
        else:
            groups[city] = [name]
    return groups


def paginate(items: list[int], page_size: int) -> list[list[int]]:
    result: list[list[int]] = []
    page: list[int] = []
    index: int = 0
    while index < len(items):
        page.append(items[index])
        if len(page) == page_size:
            result.append(page)
            page = []
        index += 1
    if page:
        result.append(page)
    return result


def make_sandwiches(orders: list[str]) -> list[str]:
    order_sandwiches = orders[:]
    ready_sandwiches: list[str] = []
    while order_sandwiches:
        sandwich = order_sandwiches.pop()
        print(f"Готую сендвіч з {sandwich}")
        ready_sandwiches.append(sandwich)
    return ready_sandwiches


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    result: list[str] = []
    if tags:
        result = tags[:]
    result.append(tag)
    return result


def build_response(data: dict, status: int = 200, **meta: str) -> dict:
    result: dict = {}
    result["data"] = data
    result["status"] = status
    result["meta"] = meta
    return result


def make_shirt(size: str = "L", text: str = "I love Python") -> str:
    return f"Розмір {size}, напис: {text}"


def make_sandwich(*ingredients: str) -> str:
    if not ingredients:
        return "Порожній сендвіч"
    return f"Сендвіч з: {', '.join(ingredients)}"


def build_profile(first: str, last: str, **info: str) -> dict[str, str]:
    info["first_name"] = first
    info["last_name"] = last
    return info


if __name__ == "__main__":
    print_dict(python_dict)

    users = [
        {"name": "Olena", "city": "Kyiv"},
        {"name": "Ivan", "city": "Lviv"},
        {"name": "Andrii", "city": "Kyiv"},
    ]
    assert group_by_city(users) == {"Kyiv": ["Olena", "Andrii"], "Lviv": ["Ivan"]}
    assert group_by_city([]) == {}

    assert paginate([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert paginate([1, 2, 3], 3) == [[1, 2, 3]]
    assert paginate([], 5) == []

    orders = ["tuna", "ham"]
    assert make_sandwiches(orders) == ["ham", "tuna"]
    assert orders == ["tuna", "ham"]

    assert add_tag("python") == ["python"]
    assert add_tag("django") == ["django"]
    assert add_tag("django", ["python", "fastapi"]) == ["python", "fastapi", "django"]

    assert build_response({"id": 1}) == {"status": 200, "data": {"id": 1}, "meta": {}}
    assert build_response({"id": 1}, request_id="abc") == {
        "status": 200,
        "data": {"id": 1},
        "meta": {"request_id": "abc"},
    }

    assert make_shirt() == "Розмір L, напис: I love Python"
    assert make_shirt(text="Hello") == "Розмір L, напис: Hello"

    assert make_sandwich("ham", "cheese") == "Сендвіч з: ham, cheese"
    assert make_sandwich() == "Порожній сендвіч"

    assert build_profile("Andrii", "K", city="Kyiv") == {
        "first_name": "Andrii",
        "last_name": "K",
        "city": "Kyiv",
    }

    print("✅ Тиждень 2: усі тести пройшли")
