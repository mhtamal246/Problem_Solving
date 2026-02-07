
size = int(input())
num = list(map(int, input().split()))

sum=0
for i in num:
    sum+=i
    
missing = (size * (size + 1)) // 2
print(missing - sum)
