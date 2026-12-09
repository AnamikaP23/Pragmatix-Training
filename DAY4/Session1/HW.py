n=4

def find(m,r,c,p):
    if r<0 or c<0 or r>=n or c>=n:
        return False

    if m[r][c]==0:
        return False

    if r==n-1 and c==n-1:
        print(p)
        return True

    m[r][c]=0

    if find(m,r+1,c,p+"D"):
        return True

    if find(m,r,c+1,p+"R"):
        return True

    if find(m,r,c-1,p+"L"):
        return True

    if find(m,r-1,c,p+"U"):
        return True

    m[r][c]=1
    return False


m=[[1,0,0,0],
   [1,1,0,1],
   [0,1,0,0],
   [1,1,1,1]]

find(m,0,0,"")