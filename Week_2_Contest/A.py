import sys
import math
input = sys.stdin.readline


n= sys.stdin.read().split()

num=[]
for i in n[1:]:
    num.append(int(i))

lim= 1000000

is_prime=[True]* (lim+1)
is_prime[0]= False
is_prime[1]= False

for i in range(2, math.isqrt(lim)+1):
    if is_prime[i]:
        for j in range(i*i, lim+1, i):
            is_prime[j]= False


answers=[]
for i in num:
    if i<4:
        answers.append("NO")
        continue
    root= math.isqrt(i)
    if root*root==i and is_prime[root]:
        answers.append("YES")
    else:
        answers.append("NO")

print("\n".join(answers))
    
    
    