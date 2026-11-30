def solve(n, x, y):
    next_sun = 0
    next_aub = 0
    for i in range(n - 1, -1, -1):
        diff = x[i] - y[i]
        cur_sun = max(diff + next_sun, next_aub)
        cur_aub = min(-diff + next_aub, next_sun)
        next_sun = cur_sun
        next_aub = cur_aub

    if next_sun > 0:
        return "Sunny"
    elif next_sun < 0:
        return "Aubrey"
    else:
        return "Draw"


t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int, input().split()))
    y = list(map(int, input().split()))

    print(solve(n, x, y))
