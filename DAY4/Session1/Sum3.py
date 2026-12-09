# #Brute force
# class Solution:
#     def threeSum(self, nums):
#         l=set()
#         if len(nums)<3:
#             return l
#         for i in range(len(nums)):
#             for j in range(i+1,len(nums)):
#                 for k in range(j+1,len(nums)):
#                     if(nums[i]+nums[j]+nums[k]==0):
#                         t=tuple(sorted([nums[i],nums[j],nums[k]]))
#                         l.add(t)
#         return [list(p) for p in l]
# s=Solution()
# print(s.threeSum([-1,0,1,2,-1,-4]))

#optimal
class Solution:
    def threeSum(self, nums):
        nums.sort()
        n=len(nums)
        re=[]
        for i in range(n-2):
            #Skip dup
            if i>0 and nums[i]==nums[i-1]:
                continue
            l=i+1
            r=n-1
            while(l<r):
                t=nums[i]+nums[l]+nums[r]
                if t==0:
                    re.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    #Skip l dup
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
                    #Skip r dup
                    while l<r and nums[r]==nums[r+1]:
                        r-=1
                elif t<0:
                    l+=1
                else:
                    r-=1
        return re
s=Solution()
print(s.threeSum([-1,0,1,2,-1,-4]))
