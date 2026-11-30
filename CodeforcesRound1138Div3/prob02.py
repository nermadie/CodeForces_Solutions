def solve(n, k, p, a):
    a.sort()
    result = 0
    for i in range(n // k):
        cur_sum = sum(a[i * k : i * k + k])
        if cur_sum < p:
            result += p
        else:
            result += cur_sum
    for i in range((n // k) * k, n):
        result += a[i]
    return result

t = int(input())

for _ in range(t):
    n, k, p = map(int, input().split())
    a = list(map(int, input().split()))

    print(solve(n, k, p, a))
