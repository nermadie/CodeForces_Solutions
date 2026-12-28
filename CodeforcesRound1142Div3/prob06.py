import sys


def solve(n, x, h):
    INF = 10**9

    a = [x[i] + h[i] for i in range(n)]

    vals = sorted(set(a))
    m = len(vals)
    rank = {v: i for i, v in enumerate(vals)}

    bit = [INF] * (m + 1)
    best = [INF] * m

    idx = rank[a[0]]
    pos = m - idx

    best[idx] = 0

    p = pos
    while p <= m:
        bit[p] = 0
        p += p & -p

    res = 0

    for j in range(1, n):
        cur = a[j]
        idx = rank[cur]
        pos = m - idx

        res = INF
        p = pos

        while p > 0:
            if bit[p] < res:
                res = bit[p]
            p -= p & -p

        prev_idx = rank.get(cur - 1, -1)

        if prev_idx != -1:
            candidate = best[prev_idx] + 1
            if candidate < res:
                res = candidate

        if res < best[idx]:
            best[idx] = res

        p = pos
        while p <= m:
            if res < bit[p]:
                bit[p] = res
            p += p & -p

    return res if res < INF else -1


input = sys.stdin.readline
t = int(input())

for _ in range(t):
    n = int(input())
    x = []
    h = []

    for _ in range(n):
        xi, hi = map(int, input().split())
        x.append(xi)
        h.append(hi)

    print(solve(n, x, h))
