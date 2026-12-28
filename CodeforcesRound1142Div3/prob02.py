def solve(s):
    n = len(s)
    if s[-1] == "L":
        return -1
    result = 3
    for i in range(1, n):
        if s[n - i - 1] == "S":
            result = result * 2 + 1
        else:
            result = result + 1

    return result


t = int(input())
for _ in range(t):
    s = input()
    print(solve(s))
