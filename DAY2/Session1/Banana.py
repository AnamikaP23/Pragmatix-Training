h=8
le=[3,6,7,11]
r= max(le)
l=1
while(l<=r):
    mid=(l+r)//2
    c=0
    for i in le:
        c=c+(i//mid)
        if(c%mid!=0):
            c=c+1
    if(c<h):
        r=mid-1
    elif(c>h):
        l=mid+1
    else:
        break
print(mid)