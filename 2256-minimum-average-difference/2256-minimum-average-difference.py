class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        s=[0]*len(nums)
        s[0]=nums[0]
        n=len(nums)
        for i in range(1,len(nums)):
            s[i]=nums[i]+s[i-1]
        m=100000
        d=0
        for i in range(len(nums)):
            a=s[i]//(i+1)
            if(i==n-1):
                b=0
            else:
                b=(s[n-1]-s[i])//(n-i-1)
            if(abs(b-a)<m):
                m=abs(b-a)
                d=i
        return d
            