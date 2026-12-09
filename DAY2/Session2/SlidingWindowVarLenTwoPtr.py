a=[3,5,7,9,11]
k=4
ln=0
l=0
r=0
for r in range (len(a)):
    if a[r]-a[l]>k:
        l+=1
    ln=max(ln,r-l+1)
print(ln)