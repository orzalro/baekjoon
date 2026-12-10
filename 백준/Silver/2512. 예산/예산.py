import sys
input= sys.stdin.readline

n = int(input())
money_list = list(map(int, input().split()))
m = int(input())

right = sum(money_list)
if right <= m:
    print(max(money_list))
else:
    left = m // n
    curr = left
    while True:
        if m >= sum([min(curr, money) for money in money_list]):
            left = curr
            curr = (left + right) // 2
            if left == curr:
                break
        else:
            right = curr
            curr = (left + right) // 2

    print(curr)