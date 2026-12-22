def solve(n, k, a, b):
    count_even_a = 0
    count_even_b = 0
    for i in range(n):
        if a[i] % 2 == 0:
            count_even_a += 1
        if b[i] % 2 == 0:
            count_even_b += 1
    if (count_even_a > count_even_b and k % 2 == 0) or (
        count_even_a < count_even_b and k % 2 == 1
    ):
        return "NO"

    return "YES"


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    print(solve(n, k, a, b))
