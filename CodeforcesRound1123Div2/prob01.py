def solve(n, c, s):
    result = 0
    for i in range(n // 2):
        if s[i] != s[n - i - 1]:
            if s[i] == c or s[n - i - 1] == c:
                result += 1
            else:
                result += 2
    return result


t = int(input())
for _ in range(t):
    n, c = input().split()
    n = int(n)
    s = input()
    print(solve(n, c, s))
