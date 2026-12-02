with open("input.txt", "r") as f:
    ids = list(map(int, f.read().split()))

counts = {}

for id in ids:
    if id in counts:
        counts[id] += 1
    else:
        counts[id] = 1

top_three = sorted(counts, key=counts.get, reverse=True)[:3]

result = top_three[0] * top_three[1] * top_three[2]

print(result)