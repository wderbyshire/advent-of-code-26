bot_path = ""

with open("day 2 input.txt", "r") as f:
    for line in f:
        bot_path = line.strip()
    f.close()

repeating_string = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

distance = 0

for point in bot_path:
    point_position = repeating_string[point]
    current_position = distance % 6

    if point_position <= current_position:
        movement = 6 - (current_position - point_position)
    else:
        movement = point_position - current_position

    distance += movement


print(distance)

