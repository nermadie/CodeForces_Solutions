def solve(m, k, a):
    a.sort()
    ans = 0
    c = [0]
    n = 2

    while n <= m:
        c = [-1] * (n // 2) + [x + 1 for x in c]

        b = []

        if n == 2:
            b.append(a[0])
            b.append(a[m - 1])
        else:
            q = n // 4

            for i in range(n // 2):
                b.append(a[i])

            for i in range(n // 2, n // 2 + q):
                b.append(a[i])

            for i in range(m - q, m):
                b.append(a[i])

        tmp = []
        for x in b:
            tmp.append(x)

        cur = 0
        for i in range(n):
            cur += c[i] * tmp[i]

        cur = cur - (n - 1) * k

        if cur > ans:
            ans = cur

        n = n * 2

    return ans


t = int(input())
for _ in range(t):
    m, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(m, k, a))
