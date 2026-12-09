#Sliding window Freq mapping
class Solution(object):
    def checkInclusion(self, s1, s2):
        n1=len(s1)
        n2=len(s2)
        if n1>n2:
            return False
        s1c=[0]*26 #26 0's for alphabets
        wc=[0]*26 #window count
        for i in range(n1):
            s1c[ord(s1[i])-ord('a')]+=1
            wc[ord(s2[i])-ord('a')]+=1
        if s1c==wc: #1st window
            return True

        #Silding window
        #1st window checked thus start from n1
        for r in range(n1,n2):
            wc[ord(s2[r])-ord('a')]+=1
            l=r-n1
            wc[ord(s2[l])-ord('a')]-=1 #removed from prev window
            if wc==s1c:
                return True
        return False
    