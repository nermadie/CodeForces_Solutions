def solve(n, a):
    dp = {(0, 0): 0, (0, 1): 0}

    for i in range(1, n):
        ndp = {}

        for (prev, cur), val in dp.items():
            for nxt in range(2):
                if cur + nxt > 1:
                    continue

                if i == n - 1 and nxt == 1:
                    continue

                if prev:
                    left = a[i - 2]
                elif cur:
                    left = a[i]
                else:
                    left = a[i - 1]

                if cur:
                    right = a[i - 1]
                elif nxt:
                    right = a[i + 1]
                else:
                    right = a[i]

                cost = abs(left - right)

                state = (cur, nxt)
                ndp[state] = min(ndp.get(state, float("inf")), val + cost)

        dp = ndp

    return min(dp.values())


t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
