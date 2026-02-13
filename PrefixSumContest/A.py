import sys
sys.stdin = open("bcount.in", "r")
sys.stdout = open("bcount.out", "w")

inp= list(map(int, input().split()))
breed=[]

for i in range(inp[0]):
    breed.append(int(input()))

one=[]
two= []
three= []
o=0
tw=0
th=0

for i in range(inp[0]):
    if breed[i]==1:
        o+=1
        one.append(o)
    else:
        one.append(o)
    if breed[i]==2:
        tw+=1
        two.append(tw)
    else:
        two.append(tw)
    if breed[i]==3:
        th+=1
        three.append(th)
    else:
        three.append(th)


for i in range(inp[1]):
    a,b= map(int, input().split())
    if a-2<0:
        print(one[b-1],     two[b-1],    three[b-1])
    else:
        print(one[b-1]-one[a-2],     two[b-1]-two[a-2],    three[b-1]- three[a-2])

    
    