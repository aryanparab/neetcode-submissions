class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x:x[1])
        nr = [intervals[0]]

        for i in range(1,len(intervals)):
            if nr[-1][1]<=intervals[i][0]:
                nr.append(intervals[i])
        return len(intervals)-len(nr)