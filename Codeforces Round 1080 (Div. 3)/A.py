import sys
input = sys.stdin.readline

Q= int(input())


for i in range(Q):
    N= int(input())
    num= list(map(int, input().split()))

    if 1 in num and 67 in num:
        print("YES")
    elif 67 in num:
        print("YES")
    else:
        print("NO")
