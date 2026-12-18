from copy import deepcopy
from collections import deque
from heapq import *

f = open("inputs/Day-12.txt").read().strip().split("\n")
f.append("")

room = None
state = 0
mundane = dict()
recursive = dict()
grid = []

for line in f:
    if len(line) < 4:
        if state == 1: # save recursive
            recursive[room] = deepcopy(grid)
            grid = []
        elif state == 2: # save mundane
            mundane[room] = deepcopy(grid)
            grid = []
        state += 1

    elif "Room" in line:
        state = 0
        line = line.split('"')
        room = line[1]
        grid = []

    else:
        grid.append(list(line))

DIRS = [(-1,0), (1,0), (0,-1), (0,1)]
LEFT, RIGHT, UP, DOWN = 0, 1, 2, 3
SIDES = [LEFT, RIGHT, UP, DOWN]
OPPOSITE = {LEFT:RIGHT, RIGHT:LEFT, UP:DOWN, DOWN:UP}


def bfs_mundane(grid):
    size = len(grid)
    centre = size // 2
    exits = [(0, centre), (size-1, centre), (centre, 0), (centre, size-1)]
    dists = dict()
    for i in SIDES:
        for j in SIDES:
            dists[(i,j)] = float("inf")

    for i in range(4):
        for j in range(i):
            start = exits[i]
            end = exits[j]

            q = deque()
            q.append((start, 0))
            seen = {start}

            while q:
                u, d = q.popleft()
                if u == end:
                    dists[(SIDES[i], SIDES[j])] = d
                    dists[(SIDES[j], SIDES[i])] = d
                    break
                for dir in DIRS:
                    v = (u[0]+dir[0], u[1]+dir[1])
                    if v[1] < len(grid) and v[0] < len(grid[0]) and v[0] >= 0 and v[1] >= 0:
                        if grid[v[1]][v[0]] == "." and v not in seen:
                            seen.add(v)
                            q.append((v, d+1))
    return dists


def bfs_recursive(grid, size):
    centre = size // 2
    exits = [(0, centre, LEFT), (centre, 0, UP), (size-1, centre, RIGHT), (centre, size-1, DOWN)]
    dists = dict()
    for i in exits:
        for j in exits:
            dists[(i[2],j[2])] = float("inf")

    for i in range(4):
        for j in range(i):
            start = exits[i]
            end = exits[j]

            q = []
            heappush(q, (0, start))
            seen = {start}

            while q:
                d, u = heappop(q)
                if u == end:
                    dists[(exits[i][2], exits[j][2])] = d
                    dists[(exits[j][2], exits[i][2])] = d
                    break
                elif (u[0], u[1]) == (end[0], end[1]):
                    d2 = grid[(u[0], u[1])][(u[2], end[2])]
                    dists[(exits[i][2], exits[j][2])] = d + d2
                    dists[(exits[j][2], exits[i][2])] = d + d2
                    break

                for dir, s in zip(DIRS, SIDES):
                    v = (u[0]+dir[0], u[1]+dir[1], OPPOSITE[s])
                    d2 = grid[(u[0], u[1])][(u[2], s)]
                    if (v[0], v[1]) in grid:
                        if d2 != float("inf") and v not in seen:
                            seen.add(v)
                            heappush(q, (d+d2+1, v))

    return dists

def solve():
    dists_0 = dict()
    for room, grid in mundane.items():
        dists = bfs_mundane(grid)
        dists_0[room] = dists

    dists_n = dists_0.copy()
    for i in range(9):
        dists_n1 = dict()
        for room, grid in recursive.items():
            new_grid = dict()
            for y in range(len(grid)):
                for x in range(len(grid[y])):
                    new_grid[(x,y)] = dists_n[grid[y][x]].copy()
            dists = bfs_recursive(new_grid, len(grid))
            dists_n1[room] = dists.copy()
        dists_n = dists_n1

    print(dists_n["T"][(LEFT, RIGHT)])

solve()




