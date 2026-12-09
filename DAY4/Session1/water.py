class Solution:
    def maxArea(self, height):
        l=0
        r=len(height)-1
        m=0
        while l<r:
            w=r-l
            h=min(height[l],height[r])
            area=w*h
            m=max(m,area)
            if(height[l]<height[r]):
                l+=1
            else:
                r-=1
        return m
s=Solution()
print(s.maxArea([1,2,3]))