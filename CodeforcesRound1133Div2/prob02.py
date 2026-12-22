def solve(n):
    print(f"? {1} {n}")
    all = int(input())
    if all < n:
        print(f"? {all + 1} {n}")
        remain = int(input())
        if remain != 0:
            print("! YES")
        else:
            print("! NO")
    else:
        print("! NO")


t = int(input())

for _ in range(t):
    n = int(input())
    solve(n)
