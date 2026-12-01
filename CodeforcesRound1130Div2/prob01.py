# A. Maximize One MEX
def solve(n: int, k: int, a: list[int]):
    if k == 1:
        print(-1)
        return

    max_pre = max(a[: n - k + 1])
    min_suf = min(a[n - k + 1 :])
    if max_pre + 1 == min_suf:
        print(-1)
    else:
        left = a.index(max_pre) + 1
        right = a.index(min_suf) + 1
        print(f"{left} {right}")


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    solve(n, k, a)
