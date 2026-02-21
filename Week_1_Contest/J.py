import sys
input= sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))

pref = [0]*n
pref[0]= 1
cur = 0
final = 0

for x in a:
    cur += x
    md = cur % n
    
    final += pref[md]
    pref[md] += 1

print(final)