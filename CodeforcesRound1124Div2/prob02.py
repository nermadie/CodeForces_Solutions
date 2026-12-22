import math


def cal_total(num):
    digits = str(num)
    result = 0
    for digit in digits:
        result += int(digit) ** 2
    return result


def solve(n, a):
    result_list = [0] * 1000
    for i in range(n):
        num = a[i]
        for _ in range(1000):
            num = cal_total(num)
        result_list[num] += 1

    result = 0
    for i in range(1000):
        if result_list[i] > 1:
            result += math.comb(result_list[i], 2)

    return result


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
