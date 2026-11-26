import sys
input = sys.stdin.readline

def rot13(c):
    c_ord = ord(c)
    if 65 <= c_ord <= 90:
        c_ord += 13
        if c_ord > 90:
            c_ord -= 26
    elif 97 <= c_ord <= 122:
        c_ord += 13
        if c_ord > 122:
            c_ord -= 26
    else:
        return c
    return chr(c_ord)

s1 = input()
s2 = ''.join([rot13(c) for c in s1])
print(s2)