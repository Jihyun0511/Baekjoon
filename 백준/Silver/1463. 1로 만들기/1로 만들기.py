# 1 <= N <= 10^6
# /3, /2, -1 의 연산 세 개를 조합해서 N을 1로 만든다
# 연산 횟수의 최솟값

import sys
input = sys.stdin.readline

N = int(input())
count = 0

dp = [0] * (N + 1)
dp[1] = 0

for i in range(2, N + 1) :
    dp[i] = dp[i - 1] + 1
    if i % 2 == 0:
        temp = dp[i//2] + 1
        if temp < dp[i]:
            dp[i] = temp
    if i % 3 == 0:
        temp = dp[i//3] + 1
        if temp < dp[i]:
            dp[i] = temp

print(dp[N])