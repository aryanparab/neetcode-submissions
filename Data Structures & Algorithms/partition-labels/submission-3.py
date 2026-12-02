class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        cnt = {}
        for i in range(len(s)):
            cnt[s[i]] = i
        ans = []
        prev,i =0 ,0
        last = cnt[s[0]]
        while i<len(s):
            last = max(last,cnt[s[i]])
            if last == i :
                ans.append(i-prev+1)
                prev = i+1
               
            
                
            i+=1
        return ans


            
