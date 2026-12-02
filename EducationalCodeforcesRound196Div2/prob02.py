# B. Rhythmic String
def solve(n, a):
    a.sort()
    list_check_a = [0] * n
    max_count = 0
    for i in range(n):
        if list_check_a[i] == 1:
            continue
        count = 0
        for j in range(i, n):
            if a[j] % a[i] == 0:
                count += 1
                list_check_a[j] = 1
        max_count = max(max_count, count)
    return n - max_count


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
