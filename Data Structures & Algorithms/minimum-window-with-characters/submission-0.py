from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l=0
        mina=99999
        hcount={}
        tcount=Counter(t)
        si=10**9
        l,have,need=0,0,len(tcount)
        if len(s)<len(t):
            return ""
        
        for r in range(len(s)):
            if s[r] in t:
                hcount[s[r]]=hcount.get(s[r],0)+1
                if hcount[s[r]]==tcount[s[r]]:
                    have+=1
                
            while have==need and l<=r:
                w=r-l+1
                if w<mina:
                    mina=w
                    si=l
       
                if s[l] in t:
                    hcount[s[l]]=hcount.get(s[l],0)-1
                    if hcount[s[l]]<tcount[s[l]]:
                        have-=1
                l+=1
        return "" if si == 10**9 else s[si : si + mina]


