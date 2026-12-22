def solve(n, a):
    envy = [0] * 128
    ALL = 0

    for x in a:
        envy[x] += 1
        ALL |= x

    min_count = n

    for i in range(7):
        bit = 1 << i
        high = 127 ^ ((bit << 1) - 1)

        count = 0
        mask = 0

        for x in range(128):
            if envy[x] and x & bit:
                count += envy[x]
                mask |= x

        if count == 0:
            continue

        need = (ALL & ~mask) & high
        size = 1 << (6 - i)

        dp = [128] * size
        dp[0] = 0

        values = set()

        for x in range(128):
            if envy[x] and not (x & bit):
                v = x >> (i + 1)
                if v:
                    values.add(v)

        for v in values:
            for j in range(size):
                nxt = j | v
                if dp[j] + 1 < dp[nxt]:
                    dp[nxt] = dp[j] + 1

        need >>= i + 1

        min_dp = min(dp[j] for j in range(size) if (j & need) == need)

        min_count = min(min_count, count + min_dp)

    return n - min_count


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
