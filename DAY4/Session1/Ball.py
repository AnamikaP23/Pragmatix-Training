class Solution(object):
    def canJump(self, nums):
        m=0
        for i in range (len(nums)):
            if i>m:
                return False
            m=max(m,i+nums[i])
            if m>=len(nums)-1:
                return True
        return True
nums = [2,3,1,1,4]
s=Solution()
print(s.canJump(nums))