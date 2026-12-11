def solve(n, a):
    pos = 0
    for i in range(n - 1, -1, -1):
        pos = 2 * a[i] - pos
    return pos // 2


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
