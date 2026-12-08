def solve(n, m, a, b):
    diffa = a[-1]
    diffb = b[-1]
    for i in range(n - 1):
        diffa += a[i] - a[i + 1] + 1
    for i in range(m - 1):
        diffb += b[i] - b[i + 1] + 1

    if diffa >= diffb:
        return 1
    else:
        return 2


t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    print(solve(n, m, a, b))
