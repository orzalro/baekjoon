import sys
input = sys.stdin.readline

def calc(n):
    dp = [1] * n
    for i in range(3, n + 1):
        dp[i - 1] = dp[i - 2] + dp[i - 3]
    return dp[i - 1], i - 2

print(*calc(int(input())))