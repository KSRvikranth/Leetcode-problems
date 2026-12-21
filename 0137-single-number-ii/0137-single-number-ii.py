class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        a=0
        for i in range(32):
            mask=1<<i
            c=0
            for j in range(len(nums)):
                if(nums[j] &mask):
                    c+=1
            if(c%3!=0):
                a|=mask
        if(a>=2**31):
            a-=2**32
        return a
                