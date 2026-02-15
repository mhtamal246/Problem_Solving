import sys
input = sys.stdin.readline

Q= int(input())

flag= True
for i in range(Q):
    N= int(input())
    num= list(map(int, input().split()))

    num.insert(0, 0)

    for i in range(1, len(num)+1):

        while n%2 == 0:
            num[i]//=2
            