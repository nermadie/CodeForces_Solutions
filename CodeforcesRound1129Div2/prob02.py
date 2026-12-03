def solve(n, a):
    mina = min(a)
    if n > mina:
        return n
    else:
        return 0


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
