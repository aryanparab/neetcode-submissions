class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        c_min,c_max =1,1
        for i in range(len(nums)):
            # temp = nums[i]*c_max
            c_max = max(nums[i]*c_max,nums[i]*c_min,nums[i])
            c_min = min(nums[i]*c_max,nums[i]*c_min,nums[i])
            res = max(res,c_max)
            
        return res