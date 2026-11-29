def solve(n, a):
    for i in range(n - 1):
        if a[i] > a[i + 1]:
            return 1
    return n


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
