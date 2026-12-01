def clean_name(raw: str) -> str:

    return " ".join(raw.split()).title()


def initials(name: str) -> str:
    
    words = name.split()
    return ".".join(word[0] for word in words) + "."


def main() -> None:
    names = ["  aNNa   maRIA  smith ", "o'brien   john", "MARY-JANE watson", "li   wei"]

    for raw in names:
        cleaned = clean_name(raw)
        print(f"{cleaned!r} -> {initials(cleaned)}")


if __name__ == "__main__":
    main()
