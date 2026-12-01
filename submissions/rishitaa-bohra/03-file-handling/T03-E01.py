
path = r"C:\Users\Rishitaa.Bohra\Downloads\Python Training -Interns\Python Training -Interns\03-file-handling\data\notes.txt"

with open(path, encoding="utf-8") as f:
    for num, line in enumerate(f, start=1):
        if num > 5:
            break
        print(num,":", line.rstrip("\n"))


def file_stats(path):
    lines = 0
    words = 0
    characters = 0
    blank = 0

    with open(path, encoding="utf-8") as f:
        for line in f:
            text = line.rstrip("\n")

            lines += 1
            words += len(text.split())
            characters += len(text)
            
            if not text.strip():
                blank += 1

    return {
        "lines": lines,
        "words": words,
        "characters": characters,
        "blank": blank
    }


stats = file_stats(path)

print("Lines:", stats["lines"])
print("Words:", stats["words"])
print("Characters:", stats["characters"])
print("Blank lines:", stats["blank"])
