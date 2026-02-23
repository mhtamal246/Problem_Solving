lst=[1,2,3]
suff= [0]*len(lst)

suff[-1] = lst[-1]
for i in range(1, len(lst)):
    suff[-1-i]= suff[-i] + lst [-i-1]

print(suff)

