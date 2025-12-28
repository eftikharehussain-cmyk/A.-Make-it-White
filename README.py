# A.-Make-it-White
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    lst = []
    count1 = 0
    for i in range(n):
        if s[i] == "B":
            lst.append(i + 1)
    _min = min(lst)
    _max = max(lst)
    if _min == 1:
        print(_max)
    if _min >= 2:
        _min -= 1
        print(_max - _min)
