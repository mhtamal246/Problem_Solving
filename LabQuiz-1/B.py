import sys
input= sys.stdin.readline

inp= int(input())

def prefixsum(lst):
    pref=lst.copy()
    for i in range(len(pref)-1):
        pref[i+1]= pref[i] + pref[i+1]
    return pref

def suffixsum(lst):
    global n
    suff=[0]*n
    suff[-1]= lst[-1]
    for i in range(1, len(lst)):
        suff[-1-i]= suff[-i] + lst [-i-1]
    
    return suff


for i in range(inp):
    n= int(input())
    lst= list(map(int, input().split()))
    lst2 = lst
    pref= prefixsum(lst)
    suff= suffixsum (lst2)
    
    min=float("inf")
    index=0

    for j in range(n):
        c= pref[j] + suff[j]
        if c<min:
            min = c
            index= j

    print(index+1)

    
