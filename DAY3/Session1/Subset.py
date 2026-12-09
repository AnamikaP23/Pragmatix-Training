class Solution(object):
    def subsets(self, nums):
        result=[]
        self.ops(0,nums,[],result)
        return result
        pass
    def ops(self,index,nums,curr,result):
        result.append(curr.copy())
        for i in range(index,len(nums)):
            curr.append(nums[i])
            self.ops(i+1,nums,curr,result)
            curr.pop()
