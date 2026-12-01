def checkCondition(a, k, x):
    n = len(a)
    bad = []

    for i in range(n):
        left = i == 0 or a[i] - a[i - 1] > k
        right = i == n - 1 or a[i + 1] - a[i] > k

        if left and right:
            bad.append(a[i])

    temp = 0
    i = 0

    while i < len(bad):
        temp += 1

        if i + 1 < len(bad) and bad[i + 1] - bad[i] <= 2 * k:
            i += 2
        else:
            i += 1

        if temp > x:
            return False

    return True


def bs_asc_first_more(arr, x, l, r):
    res = -1
    while l <= r:
        m = (l + r) // 2
        if checkCondition(a, m, x):
            res = m
            r = m - 1  # ép sang trái để lấy FIRST
        else:
            l = m + 1
    return res


def solve(n, x, a):
    max_diff = 0
    for i in range(1, n):
        max_diff = max(a[i] - a[i - 1], max_diff)
    result = bs_asc_first_more(a, x, 1, max_diff)
    return result


t = int(input())
for _ in range(t):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(n, x, a))
