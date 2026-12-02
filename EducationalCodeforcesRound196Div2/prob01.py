# A. Numbers on the Board
def solve(l, r):
    if l == 0 and r == 0:
        return 0
    if l < 0 and r > 0:
        if -l != r:
            return abs(l) + r - 2 * min(abs(l), r) - 1
        else:
            return 0
    else:
        if r != 0 and l != 0:
            return r - l
        else:
            return r - l - 1


t = int(input())
for _ in range(t):
    l, r = map(int, input().split())
    print(solve(l, r))
