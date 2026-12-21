class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        s=[]
        b=[-1]*len(nums)
        for i in range(2*(len(nums))):
            if(i>=len(nums)):
                a=i%(len(nums))
            else:
                a=i
            while s and nums[s[-1]]<nums[a]:
                b[s[-1]]=nums[a]
                s.pop()
            s.append(a)
        return b