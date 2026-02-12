
inp= int(input())
count=0
for i in range(inp):
    num= int(input())
    if num%9!=0:
        print(count)
        continue
    else:
        d_y= sum(map(int, str(num)))
        y= num + d_y
        for y in range(num, num+100):
            d_y= sum( map (int, str(y)))
            if y- d_y ==num:
                count+=1
        print(count)
        count=0
                
