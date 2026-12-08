def solve(s):
    count_len_more_than_3 = 0
    count_less_then_1 = 0
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            if count >= 3:
                count_len_more_than_3 += 1
            elif count == 1 and i != 1:
                count_less_then_1 += 1
            count = 1
    if count >= 3:
        count_len_more_than_3 += 1
    return (
        (1 if count_len_more_than_3 > 0 else 0)
        + 1
        + (1 if count_less_then_1 > 0 else 0)
    )


t = int(input())
for _ in range(t):
    s = input()
    print(solve(s))
