def solve(n, a):
    count_dict = {}
    for item in a:
        count_dict[item] = count_dict.get(item, 0) + 1
    count_list = list(count_dict.items())
    count_list.sort(key=lambda x: x[0], reverse=True)
    count_list = [list(x) for x in count_list]

    index = 0
    result_list = []
    while index < len(count_list):
        key, val = count_list[index]
        while val == 0:
            index += 1
            if index < len(count_list):
                key, val = count_list[index]
            else:
                break
        if index == len(count_list):
            break
        for i in range(index, len(count_list)):
            minus_count = min(count_list[i][1], val)
            result_list.extend([count_list[i][0]] * minus_count)
            count_list[i][1] -= minus_count
        index += 1

    return " ".join(map(str, result_list))


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
