from collections import defaultdict

f = open("inputs/Day-3.txt").read().strip().split("\n")

map = set()
squares = []
for y in range(len(f)):
    for x in range(len(f[y])):
        if f[y][x] == "#":
            map.add((x,y))
            squares.append((x,y))

height = len(f)
width = len(f[0])
part_1 = 0

def is_square(a_x, a_y, b_x, b_y):
    dx = b_x - a_x
    dy = b_y - a_y
    A, B, C, D = (a_x, a_y), (b_x, b_y), (a_x + dy, a_y - dx), (b_x + dy, b_y - dx)
    return A in map and B in map and C in map and D in map

for a in range(height*width):
    a_y = a//width
    a_x = a%width
    for b_x in range(a_x):
        part_1 += is_square(a_x, a_y, b_x, a_y)

print("Part 1:", part_1)

part_2 = 0

for a in range(len(squares)):
    a_x, a_y = squares[a]
    for b in range(a):
        b_x, b_y = squares[b]
        part_2 += is_square(a_x, a_y, b_x, b_y)

part_2 //=2

print("Part 2:", part_2)

