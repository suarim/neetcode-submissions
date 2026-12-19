class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i=0
        maxa=0
        res=set()
        for r in range(len(s)):
            while s[r] in res:
                res.remove(s[i])
                i+=1
            res.add(s[r])
            maxa=max(r-i+1,maxa)
        return maxa
