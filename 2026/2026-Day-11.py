f = open("inputs/Day-11.txt").read().strip().split("\n")

acc = 2026
for line in f:
    if "if" in line:
        cmd, cond = line.split(" if ")
        cond = cond.strip().split()
        if cond[1] == "<":
            if acc < int(cond[2]): exec(cmd)
        elif cond[1] == ">":
            if acc > int(cond[2]): exec(cmd)
    else:
        exec(line)

print("Part 1:", acc)


ranges = [[2026,2026]]

for j, line in enumerate(f[::-1]):
    new_ranges = []

    if "if" in line:
        cmd, cond = line.strip().split(" if ")
        cond = cond.strip().split()
        cmd = cmd.strip().split()
        c = int(cond[2])
        v = int(cmd[4]) if cmd[2] == "acc" else int(cmd[2])

        if cond[1] == "<":
            for r1, r2 in ranges:
                # keep the same
                if r1 >= c:
                    new_ranges.append([r1, r2])
                elif r2 >= c:
                    new_ranges.append([c, r2])
                # change
                if cmd[2] == "acc":
                    nr1, nr2 = r1 - v, r2 - v
                else:
                    nr1, nr2 = v - r1, v - r2
                nr1, nr2 = min(nr1, nr2), max(nr1, nr2)
                if nr2 < c:
                    new_ranges.append([nr1, nr2])
                elif nr1 < c:
                    new_ranges.append([nr1, c-1])

        elif cond[1] == ">":
            for r1, r2 in ranges:
                # keep the same
                if r2 <= c:
                    new_ranges.append([r1, r2])
                elif r1 <= c:
                    new_ranges.append([r1, c])

                # change
                if cmd[2] == "acc": nr1, nr2 = r1 - v, r2 - v
                else: nr1, nr2 = v - r1, v - r2
                nr1, nr2 = min(nr1, nr2), max(nr1, nr2)

                if nr1 > c:
                    new_ranges.append([nr1, nr2])
                elif nr2 > c:
                    new_ranges.append([c+1, nr2])


    else:
        line = line.strip().split()
        if line[2] == "acc":
            v = int(line[4])
            for r1, r2 in ranges:
                nr1, nr2 = r1 - v, r2 - v
                new_ranges.append([min(nr1, nr2), max(nr1, nr2)])
        else:
            v = int(line[2])
            for r1, r2 in ranges:
                nr1, nr2 = v - r1, v - r2
                new_ranges.append([min(nr1, nr2), max(nr1, nr2)])

    new_ranges.sort()
    ranges = [new_ranges[0]]

    # merge overlapping ranges
    max_span = 0
    for i in range(1, len(new_ranges)):
        if new_ranges[i][0] <= ranges[-1][1]+1:
            ranges[-1] = [ranges[-1][0], new_ranges[i][1]]
        else:
            ranges.append(new_ranges[i])
        max_span = max(max_span, ranges[-1][1] + 1 - ranges[-1][0])

total = 0
for r1, r2 in ranges:
    total += r2 + 1 - r1

print("Part 2:", total)