def solve(n, a):
    en = list(enumerate(a))
    en.sort(key=lambda x: x[1], reverse=True)
    balance = 0
    for i in range(n):
        if en[i][0] % 2 == 0:
            balance += 1
        else:
            balance -= 1
        if balance > 1 or balance < -1:
            return "NO"
    return "YES"


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(solve(n, a))
