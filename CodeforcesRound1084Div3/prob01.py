def solve(n, a):
    a.sort()
    max_a = max(a)
    result = 0
    for i in range(n - 1, -1, -1):
        if a[i] == max_a:
            result += 1
        else:
            break
    return result


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
