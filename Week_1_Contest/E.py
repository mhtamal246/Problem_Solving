import sys
input = sys.stdin.readline


n, q= map(int, input().split())
price= list(map(int, input().split()))

price.sort(reverse= True)

for i in range(len(price)-1):
    price[i+1]=price[i+1]+price[i]


result=[]
for i in range(q):
    x, y= map(int, input().split())
    
    if x==y:
        result.append(price[x-1])
    else:
        result.append(  price[x-1] - price[x-y-1]  )

for i in result:
    print(i)