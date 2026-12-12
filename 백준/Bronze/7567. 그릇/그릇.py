d = input().strip()
answer = 0
pre = ''
for i, c in enumerate(d):
    if i == 0:
        answer += 10
        pre = c
    else:
        if pre == '(':
            if c == '(':
                answer += 5
            else:
                answer += 10
                pre = c
        else:
            if c == ')':
                answer += 5
            else:
                answer += 10
                pre = c
print(answer)