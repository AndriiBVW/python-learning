# Тиждень 1: основи (твої фінальні версії з чату, без змін)


def fizzbuzz(n: int) -> str:
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


def reverse_string(s: str) -> str:
    new_text = []

    for i in range(len(s) - 1, -1, -1):
        new_text.append(s[i])

    return "".join(new_text)


def is_palindrome(s: str) -> bool:
    lowered = s.lower()
    new_str = lowered.replace(" ", "")
    return new_str == reverse_string(new_str)


def find_max(nums: list[int]) -> int | None:
    if len(nums) == 0:
        return None

    max_num = nums[0]

    for i in nums:
        if i > max_num:
            max_num = i

    return max_num


def word_count(text: str) -> dict[str, int]:
    word_count_dict: dict[str, int] = {}
    words = text.split()
    for word in words:
        word_count_dict[word] = word_count_dict.get(word, 0) + 1
    return word_count_dict


squares = [x * x for x in range(10) if x % 2 == 0]


def adult_names(users: list[dict]) -> list[str]:
    return sorted([item["name"] for item in users if item["age"] >= 18])


if __name__ == "__main__":
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(10) == "Buzz"
    assert fizzbuzz(15) == "FizzBuzz"
    assert fizzbuzz(7) == "7"

    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""

    assert is_palindrome("Racecar") is True
    assert is_palindrome("А роза упала на лапу Азора") is True
    assert is_palindrome("python") is False

    assert find_max([3, 7, 2, 9, 4]) == 9
    assert find_max([-5, -2, -9]) == -2
    assert find_max([]) is None

    assert word_count("the cat and the dog") == {"the": 2, "cat": 1, "and": 1, "dog": 1}
    assert word_count("") == {}

    assert squares == [0, 4, 16, 36, 64]

    users = [
        {"name": "Olena", "age": 25},
        {"name": "Ivan", "age": 16},
        {"name": "Andrii", "age": 30},
    ]
    assert adult_names(users) == ["Andrii", "Olena"]

    print("✅ Тиждень 1: усі тести пройшли")
