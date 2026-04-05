def test() -> None:
    print("Hej pa dig!")
    print("Hoppas du far en fin dag!")


def hello(name: str | None = None) -> None:
    if name:
        print(f"Hej, {name}!")
    else:
        print("Hej!")
    print("Hoppas du far en fin dag!")
