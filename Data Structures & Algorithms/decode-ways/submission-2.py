class Solution:
    def numDecodings(self, s: str) -> int:
        # lookup = {str(i):chr(i+64) for i in range(1,27)}
        
        dp ={len(s):1}

        def breaker(i):
            if i in dp:return dp[i]
            if s[i]=="0":return 0

            res= breaker(i+1)
            if i+1<len(s) and (s[i]=="1" or s[i]=="2" and s[i+1] in "0123456"):
                res+=breaker(i+2)
            dp[i] = res
            return res
            
            
        
        return breaker(0)
            

            
                   