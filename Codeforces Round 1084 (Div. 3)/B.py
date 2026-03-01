import sys
input= sys.stdin.readline

t= int(input())

for i in range(t):
    n= int(input())
    lst= list(map(int,input().split()))

    if len(lst)==1:
        print(1)
        continue
    
    else:
        if lst==sorted(lst):
            print(n)
        else:
            print(1)