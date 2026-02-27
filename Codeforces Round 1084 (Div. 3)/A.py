import sys
inp= sys.stdin.readline

t= int(input())

for test in range(t):
    n= int(input())
    dish=list(map(int, input().split()))
    
    mx= max(dish)
    winner= dish.count(mx)
    print(winner)
            