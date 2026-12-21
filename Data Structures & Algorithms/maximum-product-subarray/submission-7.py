class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        d1 = [1]*len(nums)

        curr_max = -float('inf')
        for i in range(len(nums)):
            if nums[i]==0:
                d1[i]= 0
            else:
                if d1[i-1]==0:
                    d1[i]=nums[i]
                else:
                    d1[i] = d1[i-1]*nums[i]
            curr_max = max(curr_max,d1[i],nums[i])
        return curr_max