def solve(x):
    if x % 2 == 1 or x % 2 == 0 and x % 4 == 0:
        return "YES"
    return "NO"


t = int(input())
for _ in range(t):
    x = int(input())
    print(solve(x))
