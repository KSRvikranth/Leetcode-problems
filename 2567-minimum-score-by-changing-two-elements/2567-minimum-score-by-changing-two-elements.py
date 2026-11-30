class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        a=min(nums)
        b=sorted(nums)

        return min(b[-3]-b[0], b[-1] - b[2],b[-2]-b[1])