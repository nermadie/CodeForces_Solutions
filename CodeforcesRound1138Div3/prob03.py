def solve(n, s):
    if n % 2 != 0:
        return "NO"
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            return "YES"
    return "NO"


t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    print(solve(n, s))
