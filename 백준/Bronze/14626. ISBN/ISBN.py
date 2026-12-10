ISBN = input().strip()

defected = 0
total = 0

for i in range(13):
    if ISBN[i] == '*':
        defected = i
    elif i % 2 == 0: # 홀수번쨰
        total += int(ISBN[i])
    else: # 짝수번째
        total += 3 * int(ISBN[i])

if defected % 2 == 0:
    for i in range(0, 10):
        if (total + i) % 10 == 0:
            print(i)
            break
else:
    for i in range(10):
        if (total + 3 * i) % 10 == 0:
            print(i)
            break