

input_data = ""

with open("./input.txt", "r", encoding="utf-8") as file:
    input_data = [x.strip() for x in file.readlines()]

# print(input_data[0], input_data[-1])
counts = {}
for i in input_data:
    if counts.get(i):
        counts[i] += 1
    else:
        counts[i] = 1

print(counts)


