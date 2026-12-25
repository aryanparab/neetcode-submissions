class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cur_sum = 0
        l,r=0,0
        counts = 0
        while r<len(nums):
            cur_sum += nums[r]
            while cur_sum>k:
                cur_sum-=nums[l]
                l+=1
                
            if cur_sum==k:
                
                counts+=1
            r+=1
        while l<len(nums) and l<=r:
            cur_sum-=nums[l]
            if cur_sum==k:
                counts+=1
            l+=1

        return counts
        