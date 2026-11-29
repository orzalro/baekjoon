import sys
input = sys.stdin.readline

n = int(input())
times = list(map(int, input().split()))

y = sum([t // 30 + 1 for t in times]) * 10
m = sum([t // 60 + 1 for t in times]) * 15

if y == m:
    print('Y M', y)
elif y > m:
    print('M', m)
else:
    print('Y', y)