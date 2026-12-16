board = open("inputs/Day-9.txt").read().strip().split("\n")

height = len(board)
width = len(board[0])

for y in range(height):
    board[y] = list(board[y])

def output():
    for line in board: print("".join(line))


# 0 - unknown, 1 - entry, 2 - blocked
UNKNOWN = 0
ENTRY = 1
BLOCKED = 2
grid = dict()
for y in range(height):
    for x in range(width):
        grid[(x,y)] = [0,0,0,0]

UP = (0,-1)
RIGHT = (1,0)
DOWN = (0,1)
LEFT = (-1,0)

DIRS = [UP, RIGHT, DOWN, LEFT]

def opposite(dir):
    return (dir[0]*-1, dir[1]*-1)

def in_board(x,y):
    if x < 0 or x >= width or y < 0 or y >= height: return False
    return True

def set_cell(pos, val):
    global board, grid
    x,y = pos
    board[y][x] = val
    if val == "#":
        for d in DIRS:
            np = (x + d[0], y + d[1])
            if in_board(np[0], np[1]):
                grid[np][DIRS.index(opposite(d))] = BLOCKED
    elif val == "|":
        for d in DIRS:
            np = (x + d[0], y + d[1])
            if in_board(np[0], np[1]):
                grid[np][DIRS.index(opposite(d))] = BLOCKED if d in [LEFT, RIGHT] else ENTRY
    elif val == "-":
        for d in DIRS:
            np = (x + d[0], y + d[1])
            if in_board(np[0], np[1]):
                grid[np][DIRS.index(opposite(d))] = ENTRY if d in [LEFT, RIGHT] else BLOCKED
    elif val == "F":
        for d in DIRS:
            np = (x + d[0], y + d[1])
            if in_board(np[0], np[1]):
                grid[np][DIRS.index(opposite(d))] = ENTRY if d in [DOWN, RIGHT] else BLOCKED
    elif val == "J":
        for d in DIRS:
            np = (x + d[0], y + d[1])
            if in_board(np[0], np[1]):
                grid[np][DIRS.index(opposite(d))] = ENTRY if d in [LEFT, UP] else BLOCKED
    elif val == "L":
        for d in DIRS:
            np = (x + d[0], y + d[1])
            if in_board(np[0], np[1]):
                grid[np][DIRS.index(opposite(d))] = ENTRY if d in [UP, RIGHT] else BLOCKED
    elif val == "7":
        for d in DIRS:
            np = (x + d[0], y + d[1])
            if in_board(np[0], np[1]):
                grid[np][DIRS.index(opposite(d))] = ENTRY if d in [LEFT, DOWN] else BLOCKED


unknowns = set()
for y in range(height):
    for x in range(width):
        if board[y][x] != ".":
            set_cell((x,y), board[y][x])
        else: unknowns.add((x,y))

for x in range(width):
    grid[(x,0)][0] = BLOCKED
    grid[(x, height-1)][2] = BLOCKED

for y in range(height):
    grid[(0,y)][3] = BLOCKED
    grid[(width-1,y)][1] = BLOCKED

def print_time():
    TIME = {".": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0}
    total = 0
    for y in range(height):
        for x in range(width):
            tf = 1 + y + 1000*x
            t = TIME[board[y][x]] * tf
            total += t
    return total

WIRES = {(0,2): "|", (1,3): "-", (0,1): "L", (0,3): "J", (1,2): "F", (2,3): "7"}
WIRE_REQ = {"|": (1,2,1,2), "-": (2,1,2,1), "7": (2,2,1,1), "L": (1,1,2,2), "J": (1,2,2,1), "F": (2,1,1,2)}

while True:
    new_unknowns = set()
    for pos in unknowns:
        x,y = pos
        if grid[(x,y)].count(BLOCKED) == 2:
            free = []
            for i in range(4):
                if grid[(x,y)][i] != BLOCKED: free.append(i)
            free.sort()
            free = tuple(free)
            set_cell((x,y), WIRES[free])
        elif grid[(x,y)].count(ENTRY) == 2:
            free = []
            for i in range(4):
                if grid[(x,y)][i] == ENTRY: free.append(i)
            free.sort()
            free = tuple(free)
            set_cell((x,y), WIRES[free])
        else:
            new_unknowns.add((x,y))
    if len(new_unknowns) == len(unknowns): break
    unknowns = new_unknowns

output()
print("Part 1:", print_time())

def follow_wire(x,y):
    global board
    wire_path = {"|": {UP:UP, DOWN:DOWN}, "-": {RIGHT:RIGHT, LEFT:LEFT}, "F":{LEFT:DOWN, UP:RIGHT},
                 "J": {RIGHT:UP, DOWN:LEFT}, "7": {RIGHT:DOWN, UP:LEFT}, "L": {DOWN:RIGHT, LEFT:UP}}
    dx,dy=0,0
    for i in range(4):
        if grid[(x,y)][i] == ENTRY:
            dx, dy = DIRS[i]

    while True:
        x, y = x+dx, y+dy
        if board[y][x] == ".": return x,y
        dx, dy = wire_path[board[y][x]][(dx, dy)]



for _ in range(height*width):
    new_unknowns = set()
    for pos in unknowns:
        x,y = pos
        updated = False
        if grid[(x, y)].count(BLOCKED) == 1 and grid[(x, y)].count(ENTRY) == 1:
            _x, _y = follow_wire(x, y)
#            print(x,y, "=>", _x,_y)
            if abs(_x - x) + abs(_y - y) == 1:
                # adjacent!
                if _x > x: grid[(x, y)][DIRS.index(RIGHT)] = BLOCKED
                elif _x < x: grid[(x, y)][DIRS.index(LEFT)] = BLOCKED
                elif _y > y: grid[(x, y)][DIRS.index(DOWN)] = BLOCKED
                elif _y < y: grid[(x, y)][DIRS.index(UP)] = BLOCKED

        if grid[(x,y)].count(BLOCKED) == 2:
            free = []
            for i in range(4):
                if grid[(x,y)][i] != BLOCKED: free.append(i)
            free.sort()
            free = tuple(free)
            if (x,y) == (5,3): print(free, "£")
            set_cell((x,y), WIRES[free])
            updated = True
        elif grid[(x,y)].count(ENTRY) == 2:
            free = []
            for i in range(4):
                if grid[(x,y)][i] == ENTRY: free.append(i)
            free.sort()
            free = tuple(free)
            set_cell((x,y), WIRES[free])
            updated = True

        if not updated: new_unknowns.add((x,y))

    if len(new_unknowns) == len(unknowns): break
    unknowns = new_unknowns

#output()
print("Part 2:", print_time())

