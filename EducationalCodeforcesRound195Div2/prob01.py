def solve(a, b):
    if a > b:
        return min(b, a - b)
    else:
        return -1


t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    print(solve(a, b))
