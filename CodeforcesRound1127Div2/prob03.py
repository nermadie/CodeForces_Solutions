from bisect import bisect_left
from math import isqrt

result = [0, 1]
next_step = 1
start_index = 1
while start_index < 200001:
    next_step += 1
    for i in range(1, isqrt(next_step) + 1):
        if next_step % i == 0:
            other = next_step // i

            if i < next_step:
                start_index += i

            if other != i and other < next_step:
                start_index += other
    start_index += next_step
    result.append(start_index)


def solve(n):
    # Binary search the index that contain first larger or equal element than n
    cost = bisect_left(result, n)
    print(cost)
    cost_clone = cost
    n_clone = n
    result_list = []
    shift = 1
    while cost_clone > 0:
        mul = min(cost // cost_clone, n_clone // cost_clone)
        block = [j + shift for j in range(mul)]
        for _ in range(cost_clone):
            result_list.extend(block)
        n_clone -= mul * cost_clone
        shift += mul
        cost_clone -= 1
        if n_clone == 0:
            break
    return " ".join(map(str, result_list))


t = int(input())
for _ in range(t):
    n = int(input())
    print(solve(n))
