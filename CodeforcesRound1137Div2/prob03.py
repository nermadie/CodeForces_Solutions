from collections import deque


def solve(n, p):
    st = deque()
    left = [-1] * n
    right = [n] * n
    for i in range(n):
        while st and p[i] < p[st[-1]]:
            st.pop()
        if st:
            left[i] = st[-1]
        st.append(i)
    st = deque()
    for i in range(n - 1, -1, -1):
        while st and p[i] < p[st[-1]]:
            st.pop()
        if st:
            right[i] = st[-1]
        st.append(i)

    result = 0
    for i in range(n):
        a = i - left[i]
        b = right[i] - i

        if a == 1 or b == 1:
            result += max(a, b)
        else:
            result += 2
    return result


t = int(input())
for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))
    print(solve(n, p))
