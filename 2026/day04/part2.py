def min_instructions(barcode):
    n = len(barcode)

    known = [
        (i, color)
        for i, color in enumerate(barcode)
        if color != "?"
    ]

    for k in range(1, n + 1):
        pattern = {}

        for i, color in known:
            j = i % k

            if j in pattern and pattern[j] != color:
                break

            pattern[j] = color
        else:
            return k


with open("input.txt") as f:
    barcode = "".join(f.read().split())

print(min_instructions(barcode))