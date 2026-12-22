def solve(n, k):
    return ((2 ** (n - k + 1)) if (n - k + 1) > 0 else 0) + 2 * (k - 1)


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    print(solve(n, k))
