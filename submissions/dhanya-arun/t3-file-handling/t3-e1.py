from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]
path = BASE_DIR / "exercises/03-file-handling/data/notes.txt"

def file_stats(path):
    with open(path, "r", encoding= "utf-8") as file:
        lines = file.readlines()

    print("First 5 lines:")
    for i,line in enumerate(lines[:5], start=1):
        print(i, line.strip())

    total_lines= len(lines)
    total_words=0
    total_chars=0
    blank_lines=0

    for line in lines:
        text = line.rstrip('\r\n')

        total_words = total_words+ len(text.split())
        total_chars = total_chars+ len(text)

        if text.strip() == "":
            blank_lines = blank_lines+1
        
    return {
        "lines": total_lines,
        "words": total_words,
        "chars": total_chars,
        "blank": blank_lines
    }

stats= file_stats(path)

print("\nFile Statistics:")
print("Lines:", stats["lines"])
print("Words:", stats["words"])
print("Characters:", stats["chars"])
print("Blank lines:", stats["blank"])