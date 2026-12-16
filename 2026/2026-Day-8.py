from functools import lru_cache
from math import sqrt

def naive(seed, start, length):
    start -= 1
    i = 0
    while len(seed) < start + length:
        seed += seed[i:2*i+1][::-1]
        i += 1
    return seed[start:start+length]

def Tinv(x):
    x -= 1
    return int((sqrt(8*x+1)-1)//2)+1

def T(x):
    if x == 0: return 0
    return int((x*(x+1))//2)

#@lru_cache(maxsize=None)
def substr(start, end):
    global SEED, SEED_LEN

    if end <= SEED_LEN:
        return SEED[start-1: end]
    ans = ""
    if start <= SEED_LEN:
        ans += SEED[start-1:]
        start = SEED_LEN + 1

    start_inv = Tinv(start-SEED_LEN)
    end_inv = Tinv(end-SEED_LEN)

    if start_inv == end_inv:
        tri_start = SEED_LEN + 1 + T(start_inv-1)
        tri_end = SEED_LEN + 1 + T(start_inv) - 1
        return ans + substr(start_inv + tri_end - end, start_inv + tri_end - start)[::-1]
    else:
        tri_start = SEED_LEN + 1 + T(start_inv-1)
        tri_end = SEED_LEN + 1 + T(start_inv) - 1
        ans += substr(start_inv, start_inv + tri_end - start)[::-1]

        for i in range(start_inv + 1, end_inv):
            ans += substr(i, i*2-1)[::-1]

        tri_start = SEED_LEN + 1 + T(end_inv-1)
        tri_end = SEED_LEN + 1 + T(end_inv) - 1
        ans += substr(end_inv + tri_end - end, end_inv*2-1)[::-1]

        return ans




SEED = "hqrnpjkg"
START = 1244
LENGTH = 16

SEED_LEN = len(SEED)

print(substr(START, START + LENGTH - 1))
OFFSET = 100000000000000
print(substr(START + OFFSET, START + LENGTH - 1 + OFFSET))

