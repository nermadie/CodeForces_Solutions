def solve(n, k, a):
    result = 0
    if k * 2 <= n:
        result += sum(a[k - 1 : n - k + 1])
        for i in range(k - 1):
            result += max(a[i], a[n - i - 1])
    else:
        for i in range(n - k + 1):
            result += max(a[k + i - 1], a[n - k - i])
    return result


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(n, k, a))
