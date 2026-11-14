def solution(n, times):
    left = 0
    right = max(times) * n
    cur = (left + right) // 2

    while True:
        temp = sum([cur // time for time in times])
        if temp < n:
            left = cur
        elif temp >= n:
            right = cur

        new_cur = (left + right) // 2
        if left == new_cur:
            cur = new_cur + 1
            break
        else:
            cur = new_cur
    return cur