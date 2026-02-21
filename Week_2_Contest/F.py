import sys
import math
input = sys.stdin.readline

n= int(input())
max= 1000000
divv= [0]* (max+1)
for i in range(n):
    x= int(input())

    div_c=0
    limit= math.isqrt(x)

    for i in range(1, limit+1):
        if x%i==0:
            div_c+=1
            pair=x//i
            if pair!=i:
                div_c+=1

    print(div_c)