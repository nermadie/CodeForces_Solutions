def solve(n, k, a):
    a.sort()
    a_count = [0] * 101
    for i in range(n):
        a_count[a[i]] += 1

    buf = 0
    for i in range(len(a_count)):
        if a_count[i] > 0 and a_count[i] + buf >= k:
            buf = a_count[i] + buf - k
        else:
            return i


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(n, k, a))
