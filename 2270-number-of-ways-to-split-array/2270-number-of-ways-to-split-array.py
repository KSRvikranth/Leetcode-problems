class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        s=0
        for i in range(len(nums)):
            s+=nums[i]
        s1=0
        c=0
        for i in range(len(nums)-1):
            s1+=nums[i]
            a=s1 
            b=s-s1 
            if(a>=b):
                c+=1
        return c