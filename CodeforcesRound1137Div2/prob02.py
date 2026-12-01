def solve(n, k, a):
    if n == k:
        return n
    shift_range = n - k + 1

    result = 0
    cur_count = 0
    for i in range(n):
        if cur_count == 0:
            cur_count = 1
        elif a[i] != a[i - 1]:
            if shift_range <= cur_count:
                result += cur_count - shift_range + 1

            cur_count = 1

        else:
            cur_count += 1
    if cur_count >= shift_range:
        result += cur_count - shift_range + 1

    return result


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(n, k, a))
