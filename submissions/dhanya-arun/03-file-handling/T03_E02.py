import os

def write_squares(path, n):
    with open(path, "w", encoding="utf-8") as file:
        for i in range(1, n+1):
            file.write(f"{i} squared is {i*i}\n")

    return n

os.makedirs("output", exist_ok=True)
count= write_squares("output/squares.txt", 8)
print("Lines written:", count)

with open("output/squares.txt", "r", encoding="utf-8") as file:
    print(file.read())