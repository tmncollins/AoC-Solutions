from collections import defaultdict

f = open("inputs/Day-1.txt").read().split("\n")

counts = defaultdict(int)

for line in f:
    n = int(line)
    counts[n] += 1

l = []
for id, freq in counts.items():
    l.append((freq, id))

l = sorted(l)
part2 = l[0][1] * l[1][1] * l[2][1]
l = l[::-1]
part1 = l[0][1] * l[1][1] * l[2][1]

print("Part 1:", part1)
print("Part 2:", part2)
