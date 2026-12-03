with open("input.txt", "r") as f:
    grid = f.read().splitlines()

trees = set()

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == "#":
            trees.add((i, j))

count = 0

for x1, y1 in trees:
    for x2, y2 in trees:
        if (x1, y1) == (x2, y2):
            continue

        dx = x2 - x1
        dy = y2 - y1

        p3 = (x1 - dy, y1 + dx)
        p4 = (x2 - dy, y2 + dx)

        if p3 in trees and p4 in trees:
            count += 1

print(count // 4)