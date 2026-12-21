"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
"""
if intervals are non overlapping i can have 1 room 
i need to divide them in sets of maximum non overlapping intervals
"""
class Solution:
    def minMeetingRooms(self, Intervals: List[Interval]) -> int:
        intervals = []
        for i in Intervals:
            intervals.append([i.start,i.end])
        
        intervals.sort(key = lambda x:x[1])
        heap = []
        for s,e in intervals:
            # print("====")
            # print(heap)
            while heap and heap[0]<=s:
                heapq.heappop(heap)
            heapq.heappush(heap,e)
            
            
           

        return len(heap)

            

