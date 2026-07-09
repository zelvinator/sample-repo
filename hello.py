def greet(names: list[str]) -> list[str]:
    return [f"Hello, {name}!" for name in names]


def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    for msg in greet(["World"]):
        print(msg)
    for msg in greet(["Alice", "Bob"]):
        print(msg)
    print(f"2 + 3 = {add(2, 3)}")
