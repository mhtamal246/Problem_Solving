import sys
input= sys.stdin.readline

t= int(input())

for x in range(t):
    n= int(input())
    b= list(map(int, input().split()))

    max= -float ("inf")


    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):

                cur= b[i]+b[j]+b[k]- (k-i)
                if cur>max:
                    max= cur
    print(max)
