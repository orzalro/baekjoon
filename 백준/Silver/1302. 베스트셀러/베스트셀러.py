import sys
input= sys.stdin.readline

n = int(input())
d = {}

for _ in range(n):
    book = input().strip()
    if book in d:
        d[book] += 1
    else:
        d[book] = 1
        
print(sorted(d, key=lambda b:(-d[b], b))[0])