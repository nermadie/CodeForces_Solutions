# B. Frogs Jump
def solve(n, f):
    count = 0
    for i in range(2):
        for j in range(n):
            if f[i][j] == "f":
                count += 1
    return 0 if count % 2 == 0 else 1


t = int(input())
for _ in range(t):
    n = int(input())
    f1 = input()
    f2 = input()
    f = [f1, f2]
    print(solve(n, f))
