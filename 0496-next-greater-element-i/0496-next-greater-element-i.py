class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s=[]
        dict1={}
        for i in range(len(nums2)):
            while s and s[-1]<nums2[i]:
                dict1[s[-1]]=nums2[i]
                s.pop()
            s.append(nums2[i])
        for i in s:
            dict1[i]=-1
        b=[]
        for i in nums1:
            b.append(dict1[i])
        return b
