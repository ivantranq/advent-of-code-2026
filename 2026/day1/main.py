"""
Day 1: Find most frequent K elements and multiply them together.
Reminds me of a LeetCode question I did recently.
We will use bucket sort on the inputs.
"""


def day_1() -> int:
    """
    Find the Top 3 most common elements and multiply them together
    """

    K_MOST_COMMON = 3
    L_LEAST_COMMON = 3

    # Open the file and read the lines.
    with open("input.txt", "r") as file:
        lines: list[str] = file.readlines()

    # Convert lines to List[int]
    nums = [int(num) for num in lines]

    counts = {}
    frequency = [[] for _ in range(len(nums) + 1)]

    # Iterate once through to get the counts
    for n in nums:
        counts[n] = 1 + counts.get(n, 0)

    for n, c in counts.items():
        frequency[c].append(n)

    top_k_frequent = []
    for c in range(1, len(frequency)):
        if frequency[-c]:
            top_k_frequent += frequency[-c]

    a, b, c = top_k_frequent[0], top_k_frequent[1], top_k_frequent[2]

    d, e, f = top_k_frequent[-1], top_k_frequent[-2], top_k_frequent[-3]

    return a * b * c, d * e * f


if __name__ == "__main__":
    a, b = day_1()
    print("Part A: ", a)
    print("Part B: ", b)
