"""
Day 2: Let's finish this tonight
"""


def day_2() -> int:
    sequence: str = "roygbv"
    distances = {}

    for i, _ in enumerate(sequence):
        for j in range(1, 7):  # include 6
            distances[f"{sequence[i]}{sequence[(i + j) % 6]}"] = j

    with open("input.txt", "r") as file:
        lines: list[str] = file.readlines()

    program: str = lines[0].strip()

    distance = 0
    current = "r"
    for c in program:
        next = c
        distance += distances[f"{current}{next}"]
        current = next

    print("Part A:", distance)

    # Part B: Rearrange to get as many consecutive letters as possible.
    # Since we always start at r, the sequence to go would be: rvbgyo
    # Brute force method would be to iterate through the string.
    # Create 6 new strings with just their letters then join them
    # in the desired sequence at the end.

    r, v, b, g, y, o = "", "", "", "", "", ""

    for c in program:
        match c:
            case "r":
                r += c
            case "v":
                v += c
            case "b":
                b += c
            case "g":
                g += c
            case "y":
                y += c
            case "o":
                o += c

    rearranged = r + v + b + g + y + o

    distance = 0
    current = "r"
    for c in rearranged:
        next = c
        distance += distances[f"{current}{next}"]
        current = next

    print("Part B:", distance)


if __name__ == "__main__":
    day_2()
