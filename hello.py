def greet(names: list[str]) -> list[str]:
    return [f"Hello, {name}!" for name in names]


def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    for greeting in greet(["Alice", "Bob", "World"]):
        print(greeting)
    print(f"2 + 3 = {add(2, 3)}")
