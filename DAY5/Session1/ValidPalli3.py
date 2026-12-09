class Solution(object):
    def ValPalThree(self, s,k):
        rev=s[::-1]
        n=len(s)
        dp=[[0]*(n+1) for _ in range(n+1)]
        for i in range (1,n+1):
            for j in range (1,n+1):
                if s[i-1]==rev[j-1]:
                    dp[i][j]=dp[i-1][j-1]+1
                else:
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1])
        lps=dp[n][n]
        mi=n-lps
        if mi==k:
            return True
        else:
            return False
s=Solution()
print(s.ValPalThree("abcdeca",2))