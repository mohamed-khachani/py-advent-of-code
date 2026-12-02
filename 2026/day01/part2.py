counts = {}

with open("input.txt", "r") as f:
    for line in f:
        num = int(line)
        counts[num] = counts.get(num, 0) + 1

first = second = third = None

for num in counts:
    if first is None or counts[num] < counts[first]:
        third = second
        second = first
        first = num

    elif second is None or counts[num] < counts[second]:
        third = second
        second = num

    elif third is None or counts[num] < counts[third]:
        third = num

print(first * second * third)