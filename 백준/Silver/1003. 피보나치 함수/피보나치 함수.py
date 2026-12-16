# 피보나치 계산 과정에서 0, 1 이 몇 번 나왔는지 각각 카운트
# 하나씩 재귀하여 카운트하면 개오래걸림
# 한 번 계산한 결과값을 저장해서 꺼내쓸 수 있게 처리한다

import sys
input = sys.stdin.readline

N = int(input())

zero = [0] * 41
one = [0] * 41
zero[0] = 1
zero[1] = 0
one[0] = 0
one[1] = 1

for i in range (2, 41):
    zero[i] = zero[i - 1] + zero[i - 2]
    one[i] = one[i - 1] + one[i - 2]

for _ in range(N):
    K = int(input())
    print(zero[K], one[K])