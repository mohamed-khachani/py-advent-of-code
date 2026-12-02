with open("input.txt", "r") as f:
    program = f.read().strip()

colors = "roygbv"

counts = {}

for color in colors:
    counts[color] = 0

for instruction in program:
    counts[instruction] += 1

current = 0
total = 0

for _ in range(len(program)):
    for distance in range(6, 0, -1):
        target = (current + distance) % 6
        color = colors[target]

        if counts[color] > 0:
            counts[color] -= 1
            total += distance
            current = target
            break

print(total)