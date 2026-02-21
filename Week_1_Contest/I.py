import sys
input= sys.stdin.readline

n= int(input())

num= list(map(int, input().split()))


max= num[0]
cur= num[0]

for i in range(1, n):
    nm= num[i]
    if cur<0:
        cur= nm
    else:
        cur+=nm
    if cur>max:
        max= cur

print(max)