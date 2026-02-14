import sys
input = sys.stdin.readline

T= int(input())
c=0
count=0
res=[]

for i in range(T):
    L, R= map(int, input().split())
    count=L
    for i in range(L, R+1):
        if count>R:
            break
        if count%10== 2:
            c+=1
            count+=1
            continue
        if count%10==3:
            c+=1
            count+=6
            continue
        if count%10==9:
            c+=1
            count+=3
            continue
        count+=1
    
    res.append(c)
    c=0

for i in res:
    print(i)