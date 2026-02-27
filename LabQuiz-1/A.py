import sys
input= sys.stdin.readline

n, q= map(int, input().split())

lst= list(map(int, input().split()))

for i in range(len(lst)-1):
    lst[i+1]= lst[i+1] + lst[i]

lst.insert(0, 0)

res= []
for i in range(q):

    L, R = map(int, input().split())

    res.append( lst[R] - lst[L-1]  )

for i in res:
    print(i)