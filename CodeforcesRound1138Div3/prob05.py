def solve(a, x, k):
    def check(n):
        if n == 0:
            return True
        m = min(n, k + 1)
        q = n // m
        r = n % m
        aubrey = (m - r) * ((1 << q) - 1) + r * ((1 << (q + 1)) - 1)
        sunny = a + n * x
        return aubrey < sunny

    left, right = 0, 30 * (k + 1)
    while left < right:
        mid = (left + right + 1) // 2
        if check(mid):
            left = mid
        else:
            right = mid - 1

    return a + left * x


t = int(input())

for _ in range(t):
    a, x, k = map(int, input().split())
    print(solve(a, x, k))
