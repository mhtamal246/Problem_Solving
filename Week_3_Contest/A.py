import sys

input = sys.stdin.readline
n, k = map(int, input().split())
a = list(map(int, input().split()))

a.sort()

mid = n // 2

lo = a[mid]
hi = a[mid] + k

while lo < hi:
    m = lo + (hi - lo + 1) // 2
    cost = 0
    flag = True
    for i in range(mid, n):
        if a[i] < m:
            cost += m - a[i]
            if cost > k:
                flag = False
                break
    if flag:
        lo = m
    else:
        hi = m - 1

print(lo)
