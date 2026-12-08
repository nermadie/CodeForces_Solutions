def solve(n, k, a):
    prefix_sum_mod = [0] * (n + 1)
    for i in range(n):
        prefix_sum_mod[i + 1] = (prefix_sum_mod[i] + a[i]) % k
    result = 0
    freq = [0] * (n + 1)
    for i in range(k + 1, n + 1):
        eligible = prefix_sum_mod[i - k - 1]
        freq[eligible] = freq[eligible] + 1
        result += freq[prefix_sum_mod[i]]

    return result


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(n, k, a))
