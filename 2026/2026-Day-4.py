f = open("inputs/Day-4.txt").read().strip().split("\n")

def match_string(a, b):
    c = ""
    for i in range(min(len(a), len(b))):
        if a[i] == b[i]: c += a[i]
        elif a[i] == "?": c += b[i]
        elif b[i] == "?": c += a[i]
        else: return False
    return c


def can_print(barcode, length):
    a = barcode[:length]
    for i in range(length, len(barcode), length):
        b = barcode[i:i+length]
        c = match_string(a, b)
        if c is False: return False
        a = c
    return True

def min_instructions(barcode):
    for i in range(1, len(barcode)):
        if can_print(barcode, i): return i
    return len(barcode)

part_1 = 0
for barcode in f:
    x = min_instructions(barcode)
#    print(x)
    part_1 += x

print("Part 1:", part_1)

part_2 = min_instructions("".join(f))
print("Part 2:", part_2)
