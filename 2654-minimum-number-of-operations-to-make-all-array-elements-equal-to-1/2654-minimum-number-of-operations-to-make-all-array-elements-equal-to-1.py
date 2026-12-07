class Solution:
    def minOperations(self, nums: List[int]) -> int:
        g=0
        for i in range(len(nums)):
            g=gcd(g,nums[i])
        if(g!=1):
            return -1
        c=0        
        for i in range(len(nums)):
            if(nums[i]==1):
                c+=1
        if(c>0):
            return len(nums)-c
        m=len(nums)
        for i in range(len(nums)):
            a=nums[i]
            for j in range(i+1,len(nums)):
                a=gcd(a,nums[j])
                if(a==1):
                    m=min(m,j-i+1)
                    break
        return m+len(nums)-2
