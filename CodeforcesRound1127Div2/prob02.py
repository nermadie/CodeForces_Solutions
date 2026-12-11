def solve(n, a):
    neg_tend = [0] * n
    pos_tend = [0] * n
    neg_tend[0] = a[0]
    pos_tend[0] = a[0]
    temp_max = a[0]
    for i in range(1, n - 1):
        temp_max = max(temp_max, a[i], a[i] + pos_tend[i - 1], a[i] - neg_tend[i - 1])
        if neg_tend[i - 1] > 0:
            neg_tend[i] = a[i]
        else:
            neg_tend[i] = a[i] + neg_tend[i - 1] * 2

        if pos_tend[i - 1] > 0:
            pos_tend[i] = a[i] + pos_tend[i - 1] * 2
        else:
            pos_tend[i] = a[i]

    return max(temp_max, a[-1] - neg_tend[-2], a[-1] + pos_tend[-2])


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
