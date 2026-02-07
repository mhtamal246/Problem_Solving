inp = open("A.txt", "r")

size= inp.readline()
nums= inp.readline().strip().split()
num=[]
for i in nums:
    num.append(int(i))
