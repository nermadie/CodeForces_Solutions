def solve(n, m, xy, v):
    adj = [[] for _ in range(n + 1)]
    for x, y in xy:
        adj[x].append(y)
        adj[y].append(x)
    dist = [-1] * (n + 1)
    dist[n] = 0
    stack = [n]
    while len(stack) > 0:
        vertice = stack.pop()
        if vertice == 1:
            continue
        for adj_to_vertice in adj[vertice]:
            if dist[adj_to_vertice] == -1:
                dist[adj_to_vertice] = dist[vertice] + 1
                stack.append(adj_to_vertice)
    result = dist[1]
    for item in v:
        result = max(result, dist[item] + 1)
    return result


t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    xy = []
    for _ in range(n - 1):
        xy.append(list(map(int, input().split())))
    v = list(map(int, input().split()))
    print(solve(n, m, xy, v))
