def min_instructions(barcode):
    n = len(barcode)

    for k in range(1, n + 1):
        pattern = ["?"] * k

        for i, color in enumerate(barcode):
            if color == "?":
                continue

            j = i % k

            if pattern[j] == "?":
                pattern[j] = color
            elif pattern[j] != color:
                break
        else:
            return k


with open("input.txt") as f:
    barcodes = f.read().splitlines()

result = sum(min_instructions(b) for b in barcodes if b)

print(result)