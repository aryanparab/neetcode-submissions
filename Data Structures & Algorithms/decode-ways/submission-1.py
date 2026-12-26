class Solution:
    def numDecodings(self, s: str) -> int:
        lookup = {str(i):chr(i+64) for i in range(1,27)}
        
        ans =set()
        def breaker(ss,cur):
            
            if ss=="":
                ans.add(cur)
                return
            x1 = ss[0]
            x2 = ss[:2]
            
            if x1  in lookup:
                breaker(ss[1:],cur+lookup[x1])
            if x2 in lookup:
                breaker(ss[2:],cur+lookup[x2])
            return
            
        breaker(s,"")
        return len(ans)
            

            
                   