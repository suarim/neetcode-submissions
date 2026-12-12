from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h=Counter(s)
        k=Counter(t)
        print(h)
        print(k)
        return h==k
        