def solve(n, p, m, a):
    result = [m - 1]
    level = [0] * (n + 1)
    enum = list(enumerate(p))
    enum.sort(key=lambda x: x[1])
    for i in range(n - 1):
        level[enum[i][0] + 2] = enum[i][1] + 1
    min_level = -1
    min_val = 999999999
    for i in range(m):
        if level[a[i]] < min_val:
            min_level = a[i]
            min_val = level[a[i]]
    for i in range(m):
        if min_level != a[i]:
            result.append(a[i])
    return " ".join(map(str, result))


t = int(input())
for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))
    m = int(input())
    a = list(map(int, input().split()))
    print(solve(n, p, m, a))
