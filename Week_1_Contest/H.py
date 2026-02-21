import sys
input= sys.stdin.readline

n, x = map(int, input().split())

num= list(map(int, input().split()))

pref= {0:1}

cur= 0
res= 0

for i in num:
    cur+= i
    cal= cur-x
    if cal in pref:
        res+= pref[cal]
    if cur in pref:
        pref[cur]+= 1
    else:
        pref[cur]= 1
print(res)