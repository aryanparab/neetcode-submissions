"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, Intervals: List[Interval]) -> int:
        intervals = []
        for i in Intervals:
            intervals.append([i.start,i.end])
        intervals.sort(key=lambda x:x[0])
        rooms=[]
        for i,j in intervals:
            if rooms and rooms[0]<=i:
                heapq.heappop(rooms)
            heapq.heappush(rooms,j)
        return len(rooms)