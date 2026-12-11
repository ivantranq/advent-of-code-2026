"""
Day 3: We start with a corner and continue until we find a tree. 
Essentially for each row, we have to check whether there are two trees next to each other.
If there are - we note the indices. Then check per row if trees exist in those same indices.


Part B: I can't really think of another solution other than an n^4 one. Quadriple for loop.
We test every 4 coordinate combinatino and skip those if there are 3 coordinates in the same
row or column.

Then we pass the 4 coordinates to a function if it is a square. It is a square if:
    1. Distance between all for coordinates is the same
    2. But we must map out which one is the top left, top right, bottom left, and bottom right corners.
"""

class Coordinate:
    """Class to represent a coordinate"""

    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col

def distance_between(c1: Coordinate, c2: Coordinate) -> float:
    """
    Uses pythagorean theorem to determine the distance between two points
    a^2 + b^2 = c^2

    Where:
        - a = row2 - row1
        - b = col2 - col1
    
    Minimum number is 0 so no need to worry about signs as everything is being squared.
    
    Args:
        c1 (Coorindate): Coordinate 1
        c2 (Coordinate): Coordinate 2
    """
    import math

    a = c2.row - c1.row
    b = c2.col - c1.col
    print(f"{a}, {b}")

    c_squared = (a)**2 + (b)**2
    print(c_squared)
    distance = math.sqrt(c_squared)
    print(distance)

    return math.sqrt(c_squared)


def is_square_distance(c1: Coordinate, c2:  Coordinate, c3:  Coordinate, c4:  Coordinate) -> bool:
    """
    Returns true if the distances between the coordinates are equal.

    Must map out which of the coordinates are the tl, tr, bl, br. When mapping out, it assumes
    the shape is in diagonal shape. Grid like squares are already handled.

    Args:
        c1 (Coordinate) : The top left coordinate
        c2 (Coordinate) : The top right coordinate
        c3 (Coordinate) : The bottom left coordinate
        c4 (Coordinate) : The bottom right coordinate
    """

    # Find left-most and mark this as top left

    # Next, find the first coordinate to the right and above top left

    # Bottom right must be under top right and to the right of it.

    # Bottom left is the remaining one.


    
def is_square(tl: Coordinate, tr:  Coordinate, bl:  Coordinate, br:  Coordinate) -> bool:
    """
    Returns if a given 4 points is a square. Grid like.
    Square:
        - all edges are equal
        - top and bottom edges on same row
        - left and right edges on same column
    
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

    with open("test.txt", "r") as file:
        lines: list[str] = file.readlines() 

    tree_map = [line.strip() for line in lines]

    square_count = 0
    for r, row in enumerate(tree_map):
        indices = [c for c, path in enumerate(row) if path == "#"]
        print(indices)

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

    tl = Coordinate(0,1)
    tr = Coordinate(1,4)
    bl = Coordinate(3,0)
    br = Coordinate(4,3)

    print(is_square_distance(tl,tr,bl,br))

    # Part 2: Includes Rotated square

if __name__ == "__main__":
    day_3()