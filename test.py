def test() -> None:
    """Print a short default greeting in Swedish."""
    print("Hej pa dig!")
    print("Hoppas du far en fin dag!")


def hello(name: str | None = None) -> None:
    """Print a greeting, optionally personalized with a name."""
    if name:
        print(f"Hej, {name}!")
    else:
        print("Hej!")
    print("Hoppas du far en fin dag!")
