def solve(n, k, s):
    suf_l = [False] * (n + 1)

    for i in range(n - 1, -1, -1):
        suf_l[i] = suf_l[i + 1] or s[i] == "l"

    cnt_o = int(s[0] == "o")
    cnt_other = int(s[0] != "o")

    ans = 0

    for i in range(1, n - 1):
        cost_w = int(s[i] != "w")
        cost_l = int(not suf_l[i + 1])

        remain = k - cost_w - cost_l

        if remain >= 0:
            o = cnt_o + min(cnt_other, remain)

            if o >= 1:
                ans = max(ans, o + 2)

        if s[i] == "o":
            cnt_o += 1
        else:
            cnt_other += 1

    return ans


t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input()
    print(solve(n, k, s))
