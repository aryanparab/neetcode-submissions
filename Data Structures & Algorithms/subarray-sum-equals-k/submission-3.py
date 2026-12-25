class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        if len(nums)==1 :
            return 1 if nums[0]==k else 0
        cur_sum = 0
        ps = {0:1}
        c = 0
        for i in range(len(nums)):
            cur_sum +=nums[i]
            x = cur_sum-k
            c += ps.get(x,0)
            ps[cur_sum] = 1+ps.get(cur_sum,0)
        return c

        