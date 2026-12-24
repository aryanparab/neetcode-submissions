"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, Intervals: List[Interval]) -> int:
        intervals = []
        for i in Intervals:
            intervals.append([i.start,i.end])
        intervals.sort(key=lambda x:x[1])
        rooms=1
        for i in range(1,len(intervals)):
            if intervals[i][0]<intervals[i-1][1]:
                rooms+=1
        return rooms