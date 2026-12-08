class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        total_sum =0
        ss =set()
        for i in range(len(s)):
            ss.add(s[i])
            total_sum+=1
        for i in range(len(t)):
            if t not in ss:return False
            total_sum-=1
        return True if total_sum == 0 else False