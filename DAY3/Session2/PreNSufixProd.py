n=[1,2,3,4]
a=[] #try not to use multiple arrays
for i in range(len(n)):
    pp=1
    for j in range(i+1,len(n)):
        pp=pp*n[j]
    for j in range(0,i):
        pp=pp*n[j]
    a.append(pp)
print(a)