class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        h={}
        for i in strs:
            ch=[0]*26
            for j in i:
                ch[ord('a')-ord(j)]+=1
            if tuple(ch) not in h:
                h[tuple(ch)]=[]
            h[tuple(ch)].append(i)
        return list(h.values())