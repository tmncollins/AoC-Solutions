from collections import *
from math import prod
from heapq import *

f = open("inputs/Day-10.txt").read().strip().split("\n")
f.append("")

DIRS = [(0,1), (1,0), (-1,0), (0,-1)]

def process(data):
    starts = set()
    ends = set()
    walls = set()
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == "#": walls.add((x,y))
            elif data[y][x] == "@": starts.add((x,y))
            elif data[y][x] == "S": ends.add((x,y))

    return starts, ends, walls

def calc_part_1(starts, ends, walls):
    shortest = []
    for start in starts:
        q = deque()
        q.append((start, 0))
        seen = {start}
        while q:
            u, d = q.popleft()
            if u in ends:
                shortest.append(d)
                break
            for dir in DIRS:
                v = (u[0] + dir[0], u[1] + dir[1])
                if v not in walls and v not in seen:
                    seen.add(v)
                    q.append((v, d+1))

    return sum(shortest)


def calc_part_2(starts, ends, walls):
    pq = []
    heappush(pq, (0, 0, tuple(starts)))
    seen = {tuple(starts): 0}

    # preprocess
    dist = dict()
    for end in ends:
        q = deque()
        dist[end] = 0
        q.append((end, 0))
        while q:
            u, d = q.popleft()
            for dir in DIRS:
                v = (u[0] + dir[0], u[1] + dir[1])
                if v not in walls and v not in dist:
                    dist[v] = d+1
                    q.append((v, d+1))

    # A*
    while pq:
        _, d, U = heappop(pq)
        complete = True
        for u in U:
            if u not in ends:
                complete = False
                break
        if complete:
            return d

        for dir in DIRS:
            u = list(U)
            for i in range(len(u)):
                _v = (u[i][0] + dir[0], u[i][1] + dir[1])
                if _v not in walls: u[i] = _v
            v = tuple(u)
            if v not in seen or seen[v] > d:
                seen[v] = d
                exp = max([dist[v] for v in u]) # heuristic
                heappush(pq, (d+1+exp, d+1, v))




data = []
part1 = 1
part2 = 1
for line in f:
    if len(line) < 5:
        starts, ends, walls = process(data)
        x1 = calc_part_1(starts, ends, walls)
        part1 *= x1

        x2 = calc_part_2(starts, ends, walls)
        part2 *= x2

        data = []
    else: data.append(line)

print("Part 1:", part1)
print("Part 2:", part2)
