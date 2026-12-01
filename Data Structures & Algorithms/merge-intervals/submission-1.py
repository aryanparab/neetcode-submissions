class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x:x[0])
        
        ans = [intervals[0]]
        for i in range(1,len(intervals)):
            if ans[-1][1]>=intervals[i][0]:
                curr = ans.pop(-1)
                ans.append([curr[0],max(curr[1],intervals[i][1])])
            else:
                ans.append(intervals[i])
            
        return ans