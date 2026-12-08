def solve(n, m, w, a):
    appeared = set()
    for i in range(n):
        appeared.add(w[i][0])
    for i in range(m):
        for j in range(len(a[i])):
            c = a[i][j].lower()
            if c not in appeared:
                return "NO"
    return "YES"


t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    w = []
    a = []
    for _ in range(n):
        w.append(input())
    for _ in range(m):
        a.append(input())
    print(solve(n, m, w, a))
