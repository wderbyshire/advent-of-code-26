def find_tree(tree_map, row, from_this_point):
    for i in range(from_this_point, len(tree_map[row])):
        if tree_map[row][i] == "#":
            return i

    return None

tree_map = []

with open("day 3 input.txt", "r") as f:
    for line in f:
        tree_map.append(line.strip())

    f.close()

number_of_squares = 0
for left_y in range(len(tree_map)):
    row = tree_map[left_y]

    left_x = find_tree(tree_map, left_y, 0)

    while left_x is not None and left_x < (len(row) - 1):
        for right_y in range(left_y, len(tree_map)):
            right_x = find_tree(tree_map, right_y, left_x + 1)

            while right_x is not None and right_x <= (len(row) - 1):
                horizontal = right_x - left_x
                vertical = right_y - left_y

                # Square 1
                first_square_botright_x = right_x + vertical
                first_square_botright_y = right_y + horizontal

                if first_square_botright_x < len(row) and first_square_botright_y < len(tree_map) and tree_map[first_square_botright_y][first_square_botright_x] == "#":
                    first_square_botleft_x = left_x + vertical
                    first_square_botleft_y = left_y + horizontal

                    if first_square_botleft_y < right_y:
                        pass
                    else:
                        if right_x != first_square_botleft_x or right_y != first_square_botleft_y:
                            if tree_map[first_square_botleft_y][first_square_botleft_x] == "#":
                                # print("First square")
                                # print("Top Left x: {} y: {}".format(left_x, left_y))
                                # print("Top Right x: {} y: {}".format(right_x, right_y))
                                # print("Bottom Left x: {} y: {}".format(first_square_botleft_x, first_square_botleft_y))
                                # print("Bottom Right x: {} y: {}".format(first_square_botright_x, first_square_botright_y))
                                # print()
                                number_of_squares += 1

                if vertical > 0:
                    # Square 2
                    second_square_botleft_x = left_x - vertical
                    second_square_botleft_y = left_y + horizontal

                    if second_square_botleft_x >= 0 and second_square_botleft_y < len(tree_map) and tree_map[second_square_botleft_y][second_square_botleft_x] == "#":
                        second_square_botright_x = right_x - vertical
                        second_square_botright_y = right_y + horizontal

                        if second_square_botleft_y < right_y:
                            pass
                        else:
                            if right_x != second_square_botleft_x or right_y != second_square_botleft_y:
                                if second_square_botright_y < len(tree_map) and tree_map[second_square_botright_y][second_square_botright_x] == "#":
                                    # print("Second square")
                                    # print("Top Left x: {} y: {}".format(left_x, left_y))
                                    # print("Top Right x: {} y: {}".format(right_x, right_y))
                                    # print("Bottom Left x: {} y: {}".format(second_square_botleft_x, second_square_botleft_y))
                                    # print("Bottom Right x: {} y: {}".format(second_square_botright_x, second_square_botright_y))
                                    # print()
                                    number_of_squares += 1

                right_x = find_tree(tree_map, right_y, right_x + 1)
        left_x = find_tree(tree_map, left_y, left_x + 1)

print(number_of_squares)


