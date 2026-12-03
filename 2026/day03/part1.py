with open("input.txt", "r") as f:
    grid = f.read().splitlines()

rows = len(grid)
cols = len(grid[0])

count = 0

for i in range(rows):
    for j in range(cols):
        if grid[i][j] != "#":
            continue

        for d in range(1, min(rows - i, cols - j)):
            if (
                grid[i][j + d] == "#"
                and grid[i + d][j] == "#"
                and grid[i + d][j + d] == "#"
            ):
                count += 1

print(count)