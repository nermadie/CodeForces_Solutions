def solve(n, m, edges, calls):
    cnt = [1] * n
    uv = [0] * (n - 1)
    vu = [0] * (n - 1)

    got_u = [0] * m
    got_v = [0] * m

    for i in range(m):
        e = calls[i] - 1
        u, v = edges[e]
        u -= 1
        v -= 1

        used = uv[e] + vu[e]

        du = cnt[v] - used
        dv = cnt[u] - used

        got_u[i] = du
        got_v[i] = dv

        cnt[u] += du
        cnt[v] += dv

        vu[e] += du
        uv[e] += dv

    cnt = [1] * n
    uv = [0] * (n - 1)
    vu = [0] * (n - 1)

    last_u = [-1] * (n - 1)
    last_v = [0] * (n - 1)
    last_du = [0] * (n - 1)
    last_dv = [0] * (n - 1)

    ans = [0] * m

    for i in range(m - 1, -1, -1):
        e = calls[i] - 1
        u, v = edges[e]
        u -= 1
        v -= 1

        if last_u[e] == -1:
            side_u = cnt[u]
            side_v = cnt[v]
        else:
            side_u = cnt[u] - last_u[e] - last_du[e]
            side_v = cnt[v] - last_v[e] - last_dv[e]

        ans[i] = got_u[i] * side_u + got_v[i] * side_v

        before_u = cnt[u]
        before_v = cnt[v]

        used = uv[e] + vu[e]

        du = cnt[v] - used
        dv = cnt[u] - used

        cnt[u] += du
        cnt[v] += dv

        vu[e] += du
        uv[e] += dv

        last_u[e] = before_u
        last_v[e] = before_v
        last_du[e] = du
        last_dv[e] = dv

    return ans


t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    edges = [tuple(map(int, input().split())) for _ in range(n - 1)]
    calls = list(map(int, input().split()))
    print(*solve(n, m, edges, calls))
