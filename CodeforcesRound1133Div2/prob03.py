def solve(n, a):
    max_gap_from_right = 0
    max_gap = 0
    max_gap_pos = 0
    prefix_max = [0] * n
    suffix_max = [0] * n
    for i in range(n - 1):
        gap = abs(a[i + 1] - a[i])
        max_gap_from_right = max(max_gap_from_right, abs(a[n - 2 - i] - a[n - 1 - i]))
        if gap > max_gap:
            max_gap = gap
            max_gap_pos = i
        prefix_max[i + 1] = max_gap
        suffix_max[i + 1] = max_gap_from_right

    max_gap_pos_left = max_gap_pos
    max_gap_val_left = a[max_gap_pos_left]
    max_gap_pos_right = max_gap_pos + 1
    max_gap_val_right = a[max_gap_pos_right]

    index = max_gap_pos_left
    min_new_max_gap = max_gap
    max_gap_with_index_left = 0
    while index >= 0:
        new_gap_with_left = 0
        if index > 0:
            new_gap_with_left = abs(a[index - 1] - max_gap_val_left * 2)

        new_gap_with_right = abs(a[max_gap_pos_right] - a[index] * 2)
        if index < max_gap_pos_left:
            new_gap_with_index = abs(a[index] - a[index + 1]) * 2
            max_gap_with_index_left = max(max_gap_with_index_left, new_gap_with_index)

        new_max_gap = max(
            new_gap_with_left, new_gap_with_right, max_gap_with_index_left
        )

        prefix_max_val = prefix_max[index - 1] if index > 0 else 0
        suffix_max_val = suffix_max[n - max_gap_pos_right - 1]

        candidate = max(new_max_gap, prefix_max_val, suffix_max_val)

        min_new_max_gap = min(min_new_max_gap, candidate)
        index -= 1

    index = max_gap_pos_right
    max_gap_with_index_right = 0
    while index < n:
        new_gap_with_left = abs(a[max_gap_pos_left] - a[index] * 2)
        new_gap_with_right = 0
        if index < n - 1:
            new_gap_with_right = abs(a[index + 1] - max_gap_val_right * 2)

        if index > max_gap_pos_right:
            new_gap_with_index = abs(a[index] - a[index - 1]) * 2
            max_gap_with_index_right = max(max_gap_with_index_right, new_gap_with_index)

        new_max_gap = max(
            new_gap_with_left, new_gap_with_right, max_gap_with_index_right
        )
        prefix_max_val = prefix_max[max_gap_pos_left]
        suffix_max_val = suffix_max[n - index - 2] if index < n - 1 else 0

        candidate = max(new_max_gap, prefix_max_val, suffix_max_val)
        min_new_max_gap = min(min_new_max_gap, candidate)
        index += 1

    return min_new_max_gap


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
