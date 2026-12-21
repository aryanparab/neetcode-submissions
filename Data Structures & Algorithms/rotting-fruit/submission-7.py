class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rotten = set()
        fresh = set()
        n,m=len(grid),len(grid[0])
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    fresh.add((i,j))
                if grid[i][j]==2:
                    rotten.add((i,j))
        
        nh = [[0,1],[1,0],[-1,0],[0,-1]] 
        if fresh==set(): return 0
        minutes = 0
        while True:
            if rotten==set():
                break
            minutes+=1
            new_rot = set()
            for i,j in rotten:
                for di,dj in nh:
                    x,y= i+di,j+dj
                    if x==-1 or x==n or y==-1 or y==m:continue
                    if (x,y) in fresh:
                        new_rot.add((x,y))
                        fresh.remove((x,y))
            rotten = new_rot
        return minutes-1 if fresh==set() else -1

