class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        d = {}
        for i in range(len(order)):
            d[order[i]] = i
        for i in range(1,len(words)):
            w1 = words[i-1]
            w2 = words[i]
            mx = min(len(w1),len(w2))
            j=0
            if w1[j]==w2[j]:
                while j<mx and w1[j]==w2[j]:
                    j+=1
                if j==mx:
                    if len(w2)<len(w1):return False

                elif d[w1[j]]>d[w2[j]]:return False
            else:
                if d[w1[j]]>d[w2[j]]:
                    return False
        return True
