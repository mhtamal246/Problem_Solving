import sys
input = sys.stdin.readline

MAX = 1000001
div_count = [0] * MAX

for i in range(1, MAX):
    for j in range(i, MAX, i):
        div_count[j] += 1

n = int(input())
out = []
for i in range(n):
    x = int(input())
    out.append(str(div_count[x]))

print('\n'.join(out))