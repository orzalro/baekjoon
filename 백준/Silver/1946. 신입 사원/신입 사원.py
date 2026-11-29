import sys
input = sys.stdin.readline

t = int(input())

for _ in range(t):
    n = int(input())
    arr = []
    for _ in range(n):
        arr.append(list(map(int, input().split())))

    arr.sort()
    min_rank = arr[0][1]
    count = 1

    for _, rank in arr:
        if rank < min_rank:
            min_rank = rank
            count += 1

    print(count)