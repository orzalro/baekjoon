n = int(input())
l = {}

for _ in range(n):
    name = input().strip()[0]
    if name in l:
        l[name] += 1
    else:
        l[name] = 1

answer = [n for n in l if l[n] >= 5]
if answer:
    print(''.join(sorted(answer)))
else:
    print('PREDAJA')