import sys
input = sys.stdin.readline
        
n,k= map(int,input().split())
lst= list(map(int, input().split()))
    
    
def is_valid(max_sum):
    need = 1
    cur = 0
    
    for num in lst:
        if cur + num > max_sum:

            need += 1
            cur = num

            if need > k:
                return False
        else:
            cur += num
            
    return True


low = max(lst)
high = sum(lst)
best_answer = high

while low <= high:
    mid = (low + high) // 2  
    
    if is_valid(mid):
        best_answer = mid
        high = mid - 1
    else:
        low = mid + 1
        
print(best_answer)

