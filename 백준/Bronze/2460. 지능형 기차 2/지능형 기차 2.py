answer = 0
count = 0
for _ in range(10):
    a, b = map(int, input().split())
    count += b - a
    answer = max(answer, count)
print(answer)