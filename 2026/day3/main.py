"""
Day 3: We start with a corner and continue until we find a tree. 
Essentially for each row, we have to check whether there are two trees next to each other.
If there are - we note the indices. Then check per row if trees exist in those same indices.

"""

def day_3():

    with open("test.txt", "r") as file:
        lines: list[str] = file.readlines() 

    tree_map = [line.strip() for line in lines]

    square_count = 0
    for r, row in enumerate(tree_map):
        top_left = False
        indices = []
        for c, col in enumerate(row):
            if col == "#" and top_left:
                indices.append(c)

            if col == "#" and not top_left:
                top_left = True
                indices.append(c)

        print(indices)

        if len(indices) < 2:
            continue

        for k in range(len(indices)-1):
            i = r + 1
            while i < len(tree_map):
                if tree_map[i][indices[k]] == "#" and tree_map[i][indices[k+1]] == "#":
                    square_count += 1
                i += 1

    print(square_count)

if __name__ == "__main__":
    day_3()