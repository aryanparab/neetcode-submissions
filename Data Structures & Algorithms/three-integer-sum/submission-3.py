class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        for i in range(len(nums)):
            
            if i>0 and nums[i]==nums[i-1]:continue

            for j in range(i+1,len(nums)):
                if j>i+1 and nums[j]==nums[j-1]:continue
                k = -1*(nums[i]+nums[j])
                if k<nums[i]:continue
                l,r = j+1 , len(nums)-1
                while l<=r:
                    mid = (l+r)//2
                    if nums[mid]==k:
                        ans.append([nums[i],nums[j],nums[mid]])
                        break
                    elif nums[mid]<k:
                        l = mid+1
                    else:
                        r= mid-1
        return ans
