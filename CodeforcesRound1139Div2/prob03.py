# C. Double Split Experiment
def solve(n, a):
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = a[i] + prefix[i]

    result = 0
    target = prefix[-1] + 1
    suffix_cnt = {}
    suffix_cur = 0
    # (L + 1) == (S + 1) / (R + 1)
    for i in range(n - 2, 0, -1):
        suffix_cur += a[i + 1]
        divisor = suffix_cur + 1
        suffix_cnt[divisor] = suffix_cnt.get(divisor, 0) + 1

        left = prefix[i] + 1
        if left == 0:
            if target == 0:
                result += n - i - 1
        elif target % left == 0:
            result += suffix_cnt.get(target // left, 0)
    return result


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
