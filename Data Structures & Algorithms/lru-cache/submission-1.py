class Node:
    def __init__(self,key="0",val="0"):
        self.key = key
        self.val = val
        self.next = None
        self.prev =None
class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.ll = 0
        self.head = Node()
        self.tail = Node()
        self.head.next=self.tail
        self.tail.prev = self.head
        
    def get(self, key: int) -> int:
        start = self.head
        ans = -1
        while start and start.key !=key:
            start = start.next
        if start== None:return ans
        #remove from current position 
        ans = start.val
        start.prev.next = start.next
        start.next.prev = start.prev
        # add to end 
        self.tail.prev.next = start
        start.prev= self.tail.prev

        start.next = self.tail
        self.tail.prev = start
        
        return ans
        

    def put(self, key: int, value: int) -> None:
        start = self.head
        while start and start.key !=key:
            start = start.next
        if start== None:
            new = Node(key,value)
            new.next = self.tail
            new.prev = self.tail.prev

            self.tail.prev.next = new
            self.tail.prev = new

            self.ll+=1
            if self.ll>self.cap:
                self.head.next = self.head.next.next
                self.head.next.prev = self.head
               
                self.ll-=1
        else:
            start.val = value
            #remove from current position 
            start.prev.next = start.next
            start.next.prev = start.prev
            # add to end 
            self.tail.prev.next = start
            start.prev= self.tail.prev

            start.next = self.tail
            self.tail.prev = start


        
