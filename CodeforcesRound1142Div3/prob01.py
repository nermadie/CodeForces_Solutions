def solve(n, a):
    max_val = max(a)
    max_index = a.index(max_val)
    if max_index == 0 or max_index == n - 1 or a[-1] == max_val:
        return max_val - 1
    return max_val - 2


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
