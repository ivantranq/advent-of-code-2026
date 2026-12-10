"""
Day 3: We start with a corner and continue until we find a tree. 
Essentially for each row, we have to check whether there are two trees next to each other.
If there are - we note the indices. Then check per row if trees exist in those same indices.

"""

class Coordinate:
    """Class to represent a coordinate"""

    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col

def is_square(tl: Coordinate, tr:  Coordinate, bl:  Coordinate, br:  Coordinate) -> bool:
    """
    Returns if a given 4 points is a square.
    Square:
        - all edges are equal
        - top and bottom edges on same row
        - left and right edges on smae column
    
    Args:
        tl (Coordinate) : The top left coordinate
        tr (Coordinate) : The top right coordinate
        bl (Coordinate) : The bottom left coordinate
        br (Coordinate) : The bottom right coordinate
    """

    top_edge_same_row = tl.row == tr.row
    bottom_edge_same_row = bl.row == bl.row
    left_edge_same_col = tl.col == bl.col
    right_edge_same_col = tr.col == br.col

    if not( top_edge_same_row and bottom_edge_same_row and left_edge_same_col and right_edge_same_col):
        return False

    len_top_edge = tr.col - tl.col
    len_bottom_edge = br.col - bl.col
    len_left_edge = bl.row - tl.row
    len_right_edge = br.row - tr.row

    return len_top_edge == len_bottom_edge == len_left_edge == len_right_edge


def day_3():

    with open("input.txt", "r") as file:
        lines: list[str] = file.readlines() 

    tree_map = [line.strip() for line in lines]

    square_count = 0
    for r, row in enumerate(tree_map):
        indices = [c for c, path in enumerate(row) if path == "#"]

        if len(indices) < 2:
            continue

        for k in range(len(indices)-1):
            tl = Coordinate(row=r, col=indices[k])
            right_pointer = k + 1
            while right_pointer < len(indices):
                tr = Coordinate(row=r, col=indices[right_pointer])
                i = r + 1
                while i < len(tree_map):
                    bl = Coordinate(row=i, col=indices[k])
                    br = Coordinate(row=i, col=indices[right_pointer])
                    if (tree_map[bl.row][bl.col] == tree_map[br.row][br.col] == "#") and is_square(tl, tr, bl, br):
                        square_count += 1
                    i += 1
                right_pointer += 1

    print("Part A: ",square_count)

    # Part 2: Includes Rotated square

if __name__ == "__main__":
    day_3()