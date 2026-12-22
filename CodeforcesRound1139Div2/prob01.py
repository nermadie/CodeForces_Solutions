# A. Domino String
def solve(n, s):
    for i in range(1, n):
        if s[i] != s[i - 1]:
            return i
    return n


t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    print(solve(n, s))
