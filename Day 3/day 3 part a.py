def find_tree(row, from_this_point):
    for i in range(from_this_point, len(row)):
        if row[i] == "#":
            return i

    return None

tree_map = []

with open("day 3 input.txt", "r") as f:
    for line in f:
        tree_map.append(line.strip())

    f.close()

find_tree(tree_map[0], 1)

num_of_squares = 0

for row_index in range(len(tree_map)):
    row = tree_map[row_index]
    left_corner = find_tree(row, 0)

    while left_corner is not None and left_corner < (len(row) - 1):
        right_corner = find_tree(row, left_corner+1)

        while right_corner is not None and right_corner <= (len(row) - 1):
            width = right_corner - left_corner

            if row_index + width >= len(tree_map):
                break
            else:
                if tree_map[row_index + width][left_corner] == "#" and tree_map[row_index + width][right_corner] == "#":
                    num_of_squares += 1

            right_corner = find_tree(row, right_corner+1)

        left_corner = find_tree(row, left_corner+1)

print(num_of_squares)