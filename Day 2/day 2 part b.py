bot_path = ""

with open("day 2 input.txt", "r") as f:
    for line in f:
        bot_path = line.strip()
    f.close()

path_letter_count = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
repeating_string = "roygbv"
letter_order = "rvbgyo"
for letter in bot_path:
    path_letter_count[letter] += 1

total_distance = 6
prev_letter = None
for letter in letter_order:
    if prev_letter is not None and path_letter_count[letter] > 0:
        start_index = repeating_string.find(prev_letter)
        new_index = repeating_string.find(letter)
        if new_index < start_index:
            movement = 6 - (start_index - new_index)
        else:
            movement = new_index - start_index
        # print(prev_letter, "to", letter, "with distance of", movement)
        total_distance += movement
        prev_letter = letter
    elif prev_letter is None:
        prev_letter = letter

    if path_letter_count[letter] > 0:
        total_distance += (path_letter_count[letter] - 1) * 6
print(path_letter_count)
print(total_distance)

