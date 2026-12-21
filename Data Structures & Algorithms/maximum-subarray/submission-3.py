class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cs = 0
        res= 0
        if max(nums)<=0:return max(nums)
        if min(nums)>=0:return sum(nums)
        for i in nums:
            cs = i+cs
            if cs<0:
                cs = 0
            res = max(res,cs)
        return res
