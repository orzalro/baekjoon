import sys
input = sys.stdin.readline

s = input().strip()
l = len(s)
c = set()

for i in range(1, l + 1):
    n = 0
    while n + i <= l:
        c.add(s[n:n + i])
        n += 1

print(len(c))