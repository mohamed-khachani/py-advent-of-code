with open("input.txt", "r") as f:
    program = f.read().strip()

colors = "roygbv"
position = 0

for instruction in program:
    position += 1

    while colors[position % 6] != instruction:
        position += 1

print(position)