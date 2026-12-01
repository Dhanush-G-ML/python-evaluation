def hanoi(n, source="A", target="C", spare="B"):
    if n == 0:
        return []

    return (
        hanoi(n - 1, source, spare, target)
        + [(n, source, target)]
        + hanoi(n - 1, spare, target, source)
    )


def hanoi_move_count(n):
    return 2 ** n - 1


def is_valid_solution(n, moves):
    pegs = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }

    for disk, src, dst in moves:
        if src not in pegs or dst not in pegs:
            return False

        if not pegs[src]:
            return False

        top_disk = pegs[src][-1]

        if top_disk != disk:
            return False

        if pegs[dst] and pegs[dst][-1] < disk:
            return False

        pegs[src].pop()
        pegs[dst].append(disk)

    return pegs["A"] == [] and pegs["B"] == [] and pegs["C"] == list(range(n, 0, -1))


for disk, src, dst in hanoi(3):
    print(f"Move disk {disk} from {src} to {dst}")

print(len(hanoi(3)), hanoi_move_count(3))
print(len(hanoi(10)), hanoi_move_count(10))
print(is_valid_solution(4, hanoi(4)))
print(is_valid_solution(3, [(1, "A", "C"), (3, "A", "B")]))