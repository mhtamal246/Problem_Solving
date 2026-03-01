import bisect
import sys

input = sys.stdin.readline
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

ans = 0

for i in range(n):
    idx = bisect.bisect_left(b, a[i])
    min_dist = float('inf')

    if idx < m:
        min_dist = min(min_dist, abs(b[idx] - a[i]))

    if idx > 0:
        min_dist = min(min_dist, abs(b[idx - 1] - a[i]))
    
    ans = max(ans, min_dist)

print(ans)
