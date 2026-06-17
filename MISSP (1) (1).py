t = int(input())

for _ in range(t):
    n = int(input())

    ans = 0

    for _ in range(n):
        doll = int(input())
        ans ^= doll

    print(ans)
