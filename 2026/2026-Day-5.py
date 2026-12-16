COMMANDS = "[5] [*6] [1->9] [oct] [/3] [3] [*7] [bksp] [0->9]"

def append(A, x):
    return x * 10 + A

def mult(A, x):
    return A * x

def div(A, x):
    return x // A

def replace(STR, x):
    A, B = STR
    return int(str(x).replace(A,B))

def base8(_, x):
    return int(oct(x)[2:])

commands = []

for CMD in COMMANDS.replace("[", "").replace("]", "").strip().split():
    if CMD == "oct": commands.append((base8, None))
    elif CMD == "bksp": commands.append((div, 10))
    elif "->" in CMD: commands.append((replace, CMD.split("->")))
    elif "*" in CMD: commands.append((mult, int(CMD[1:])))
    elif "/" in CMD: commands.append((div, int(CMD[1:])))
    else: commands.append((append, int(CMD)))

seen = {0}

for _ in range(3):
    new_seen = set()
    for num in seen:
        new_seen.add(num)
        for cmd, v in commands:
            new_seen.add(cmd(v, num))
    seen = new_seen

print("Part 1:", sum(seen))

seen = {0}

while True:
    new_seen = set()
    for num in seen:
        new_seen.add(num)
        for cmd, v in commands:
            new_num = cmd(v, num)
            if new_num < 10000:
                new_seen.add(new_num)
    if len(seen) == len(new_seen): break
    seen = new_seen

print("Part 2:", sum(seen))
