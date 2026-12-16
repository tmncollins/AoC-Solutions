from collections import *

f = open("inputs/Day-6.txt").read().strip().split("\n")

lights = defaultdict(set)
for line in f:
    light, connections = line.split("-")
    connections = connections.split(",")
    for c in connections:
        lights[light].add(c)
        lights[c].add(light)

corners = []
edges = []
middle = []
size = int(len(lights) ** 0.5)

for light, connections in lights.items():
    if len(connections) == 2: corners.append(light)
    elif len(connections) == 3: edges.append(light)
    else: middle.append(light)

def shortest_path(a, b):
    q = deque()
    seen = dict()
    q.append((a, 0))
    while True:
        u, d = q.popleft()
        for v in lights[u]:
            if v not in seen:
                seen[v] = u
                q.append((v, d+1))

                if v == b:
                    path = [b]
                    while v != a:
                        v = seen[v]
                        path.append(v)
                    return path[::-1]

grid = [["?" for _ in range(size)] for _ in range(size)]
grid[0][0] = corners[0]

def output():
    global grid, size
    for y in range(size):
        print("  ".join(grid[y]))
    print()

sp_A = shortest_path(corners[0], corners[1])
sp_B = shortest_path(corners[0], corners[2])
sp_C = shortest_path(corners[0], corners[3])

shortest_paths = sorted([(len(sp_A), sp_A), (len(sp_B), sp_B), (len(sp_C), sp_C)])
sp_down_left = shortest_paths[1][1]
top_left = corners[0]
top_right = shortest_paths[0][1][-1]
bottom_left = shortest_paths[1][1][-1]
bottom_right = shortest_paths[2][1][-1]
sp_down_right = shortest_path(top_right, bottom_right)

for y in range(size):
    sp = shortest_path(sp_down_left[y], sp_down_right[y])
    for x in range(size):
        grid[y][x] = sp[x]

m = size // 2
print("Part 1:", grid[m][m])


def rotate():
    global grid
    grid = list(zip(*grid[::-1]))

def flipX():
    global grid
    for y in range(len(grid)):
        grid[y] = grid[y][::-1]

def flipY():
    global grid
    grid = grid[::-1]

def get_coord(v):
    for y in range(size):
        for x in range(size):
            if grid[y][x] == v:
                return x,y

ID_1 = (47,30)
ID_2 = (29,59)
ID_3 = (56,35)

def check_grid():
    c1 = get_coord("1")
    c2 = get_coord("2")
    c3 = get_coord("3")

    if c2[0] - c1[0] != ID_2[0]-ID_1[0] or c2[1] - c1[1] != ID_2[1]-ID_1[1]: return False
    if c3[0] - c1[0] != ID_3[0]-ID_1[0] or c3[1] - c1[1] != ID_3[1]-ID_1[1]: return False
    return True

def part_2():
    x,y = get_coord("2026")
    c1 = get_coord("1")
    dc1 = (ID_1[0]-c1[0], ID_1[1]-c1[1])
    print("Part 2:", x+dc1[0], y+dc1[1])

for i in range(4):
    if check_grid(): part_2()
    flipX()
    if check_grid(): part_2()
    flipY()
    if check_grid(): part_2()
    flipX()
    if check_grid(): part_2()
    flipY()
    rotate()



