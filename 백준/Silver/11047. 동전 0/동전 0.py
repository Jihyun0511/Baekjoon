import sys
input = sys.stdin.readline

N, K = map(int, input().split())

coins = []
for i in range (N):
    coins.append(int(input()))

count = 0
for i in range (N):
    coin = coins[N - i - 1]
    count += K // coin
    K %= coin

print(count)