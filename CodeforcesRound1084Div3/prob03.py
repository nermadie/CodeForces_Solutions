from collections import deque


def solve(n, s):
    dq = deque()
    for i in range(n):
        if dq and dq[-1] == s[i]:
            dq.pop()
        else:
            dq.append(s[i])
    if dq:
        return "NO"
    else:
        return "YES"


t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    print(solve(n, s))
