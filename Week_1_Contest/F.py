import sys
input=sys.stdin.readline

t= int(input())

for i in range(t):
    n= int(input().strip())
    red= list(map(int, input().split()))
    
    m= int(input().strip())
    blue= list(map(int, input().split()))

    red_max= 0
    cur= 0

    for rd in red:
        cur+= rd
        if cur> red_max:
            red_max= cur

    blue_max= 0
    cur= 0

    for bl in blue:
        cur+= bl
        if cur> blue_max:
            blue_max= cur

    print(red_max+blue_max)
