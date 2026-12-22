# B. Koshary II
def solve(x, k):
    max_dis_with_k = ((k % 2) * 3) + ((k // 2) * 5)
    min_dis_with_k = (k % 2) + ((k // 2) * 3)
    if x > max_dis_with_k or x < min_dis_with_k:
        return "NO"
    return "YES"


t = int(input())
for _ in range(t):
    x, k = map(int, input().split())
    print(solve(x, k))
