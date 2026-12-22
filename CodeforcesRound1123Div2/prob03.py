import math


def solve(n, x, a):
    if x == 1:
        return 0
    available_factor_of_x = []
    bound = math.isqrt(300000)

    for i in range(2, bound):
        if x % i == 0:
            available_factor_of_x.append(i)
            while x % i == 0:
                x //= i

    if x not in available_factor_of_x and x != 1:
        available_factor_of_x.append(x)

    result = 0
    for i in range(len(available_factor_of_x)):
        temp_sum = 0
        for item in a:
            if item % available_factor_of_x[i] == 0:
                temp_sum += item
        result = max(result, temp_sum)
    return result


t = int(input())
for _ in range(t):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(n, x, a))
