# C. Big XOR
def solve(n):
    exp = 0
    for i in range(1, 20):
        if 2**i > n:
            exp = i
            break
    xor_res = 0
    or_res = 0
    for i in range(1, n):
        xor_res ^= i
        or_res |= i
    or_res |= n
    xor_res ^= n * 2

    result = [0] * n
    result[-1] = 1

    bin_xor = list(bin(xor_res)[2:])
    index = 0
    while xor_res < or_res * 2:
        if bin_xor[index] == "1":
            index += 1
            continue

        bin_xor[index] = "1"
        result[2 ** (exp - index - 1) - 1] = 1
        xor_res += 2 ** (exp - index)
        if index < len(bin_xor) - 1:
            if bin_xor[index + 1] == "1":
                xor_res -= 2 ** (exp - index - 1)
                bin_xor[index + 1] = "0"
            else:
                xor_res += 2 ** (exp - index - 1)
                bin_xor[index + 1] = "1"
        index += 1
    return " ".join(map(str, result))


t = int(input())
for _ in range(t):
    n = int(input())
    print(solve(n))
