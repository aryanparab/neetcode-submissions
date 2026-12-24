class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        current = set()
        l,r = 0,0
        ans = 0
        while r<len(s):
            if s[r] not in current:
                current.add(s[r])
                ans = max(ans,r-l+1)
                r+=1
            else:
                while s[l]!=s[r]:
                    current.remove(s[l])
                    l+=1
                current.remove(s[l])
                l+=1
                # ans = max(ans,r-l)

        return ans 