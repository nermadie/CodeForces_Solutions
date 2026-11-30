from collections import deque


def solve(n, m):
    parent = list(range(n))
    size = [1] * n

    adj = [[] for _ in range(2 * n)]
    indegree = [0] * (2 * n)

    for _ in range(m):
        u, v, c = map(int, input().split())
        u -= 1
        v -= 1

        a = u
        b = v
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]

        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

        x = 2 * u + c - 1
        y = 2 * v + 2 - c
        adj[x].append(y)
        indegree[y] += 1

        x = 2 * v + c - 1
        y = 2 * u + 2 - c
        adj[x].append(y)
        indegree[y] += 1

    q = deque()
    for i in range(2 * n):
        if indegree[i] == 0:
            q.append(i)

    while q:
        u = q.popleft()
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)

    ans = set()
    for i in range(2 * n):
        if indegree[i] > 0:
            x = i // 2
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            ans.add(x)

    return len(ans)


t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    print(solve(n, m))
