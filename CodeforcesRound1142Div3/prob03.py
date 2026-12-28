def solve(n, s):
    min_sum = n * (n + 1) // 2

    if s < min_sum:
        return "-1"

    extra = s - min_sum
    start = 1 + extra // n

    nmv = []

    if extra % n == 0:
        for i in range(n):
            nmv.append(start + i)
    else:
        missing = n - extra % n

        for i in range(n + 1):
            if i != missing:
                nmv.append(start + i)

    return " ".join(map(str, nmv))


t = int(input())

for _ in range(t):
    n, s = map(int, input().split())
    print(solve(n, s))
