import sys
input = sys.stdin.readline

n, q = map(int, input().split())

grid = []
for i in range(n):
    grid.append(input().strip())


prefix = []
for i in range(n + 1):
    row = []
    for j in range(n + 1):
        row.append(0)
    prefix.append(row)

for i in range(1, n + 1):
    for j in range(1, n + 1):
        val = 1 if grid[i - 1][j - 1] == '*' else 0
        prefix[i][j] = val + prefix[i - 1][j] + prefix[i][j - 1] - prefix[i - 1][j - 1]

res = []
for i in range(q):
    y1, x1, y2, x2 = map(int, input().split())
    ans = prefix[y2][x2] - prefix[y1 - 1][x2] - prefix[y2][x1 - 1] + prefix[y1 - 1][x1 - 1]
    res.append(str(ans))

for i in res:
    print(i)
