import heapq
class MedianFinder:

    def __init__(self):
        self.lhs=[]
        self.rhs = []

    def addNum(self, num: int) -> None:
        if self.rhs and num>self.rhs[0]:
            heapq.heappush(self.rhs,num)
        else:
            heapq.heappush_max(self.lhs,num)

        
        if len(self.lhs)>len(self.rhs)+1:
            heapq.heappush(self.rhs,heapq.heappop_max(self.lhs))
        if len(self.rhs)>len(self.lhs)+1:
            heapq.heappush_max(self.lhs,heapq.heappop(self.rhs))

    def findMedian(self) -> float:
        if len(self.lhs)>len(self.rhs):
            return self.lhs[0]
        elif len(self.rhs)>len(self.lhs):
            return self.rhs[0]
        else:
            return (self.lhs[0] + self.rhs[0])/2
        
        