from math import gcd


def solve(l, a, b):
    g1 = gcd(l, a)
    g2 = gcd(l, b)
    common = (g1 // gcd(g1, g2)) * g2
    return l // common


t = int(input())
for _ in range(t):
    l, a, b = map(int, input().split())
    print(solve(l, a, b))
