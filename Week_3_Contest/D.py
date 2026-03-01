import sys
input = sys.stdin.readline
n, t = map(int, input().split())
lst = list(map(int, input().split()))

lo, hi = 1, min(lst) * t

while lo < hi:
    mid = (lo + hi) // 2
    total = 0
    for k in lst:
        total += mid // k
    if total >= t:
        hi = mid
    else:
        lo = mid + 1

print(lo)