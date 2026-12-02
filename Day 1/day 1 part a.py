input_list = []

with open("part a input.txt", "r") as f:
    for line in f:
        input_list.append(int(line.strip()))
    f.close()

num_dict = {}

for item in input_list:
    if item in num_dict.keys():
        num_dict[item] += 1
    else:
        num_dict[item] = 1

num1 = [0,0]
num2 = [0,0]
num3 = [0,0]

for key, value in num_dict.items():
    if value > num1[1]:
        temp = num2
        num2 = num1.copy()
        num3 = temp
        num1 = [key, value]
    elif value > num2[1]:
        num3 = num2.copy()
        num2 = [key, value]
    elif value > num3[1]:
        num3 = [key, value]

print(num1[0] * num2[0] * num3[0])
