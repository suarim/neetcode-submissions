from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1counter=Counter(s1)
        i=0
        while i<len(s2):
            start=i
            end=start+len(s1)
            s2counter=Counter(s2[start:end])
            if s1counter==s2counter:
                return True
            i+=1
        return False
