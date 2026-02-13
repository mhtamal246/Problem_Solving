import sys
input = sys.stdin.readline 

T= int(input())

result=[]
for i in range(T):
    N= int(input())
    lst= list(map(int, input().split()))
    for i in range(N-1):
        lst[i+1]= lst[i]+lst[i+1]

    Q= int(input())
    for i in range(Q):
        L, R= map(int, input().split())
        if L==1:
            result.append( lst[R-1] )
        else:
            result.append( lst[R-1]-lst[L-2] )

for i in result:
    print(i)
            