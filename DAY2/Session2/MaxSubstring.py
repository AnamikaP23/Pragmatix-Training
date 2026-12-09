s="abcabcbb"
ln=1
l=0
for r in range (len(s)):
    if s[r]-a[l]>k:
        l+=1
    ln=max(ln,r-l+1)
print(ln)