class Solution(object):
    def floodFill(self, image, sr, sc, color):
        if(image[sr][sc]==1):
            image[sr][sc]=color
            floodFill(image, sr+1, sc, color)
            floodFill(image, sr-1, sc, color)
            floodFill(image, sr, sc+1, color)
            floodFill(image, sr, sc-1, color)
        return image
        
        



class Solution(object):
    def numDecodings(self, s):
        if not s or s=='0':
            return 0
        n=len(s)
        dp=[0]*(n+1)
        for i in range(2,n+1): #0->0,1->1
            #1digit
            oneDigit=int(s[i-1:i])
            if 1<=oneDigit<=9:
                dp[i]=dp[i]+dp[i-1]
            #2digit
            twoDigit=int(s[i-2:i])
            if 10<=oneDigit<=26:
                dp[i]=dp[i]+dp[i-2]
        return dp[n]