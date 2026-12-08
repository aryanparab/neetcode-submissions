class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):return False
        ss ={}
        for i in range(len(s)):
            ss[s[i]] = ss.get(s[i],0)+1
           
        for i in range(len(t)):
            if t[i] not in ss or ss[t[i]]-1 <0:return False
            ss[t[i]]-=1
        
        return True 