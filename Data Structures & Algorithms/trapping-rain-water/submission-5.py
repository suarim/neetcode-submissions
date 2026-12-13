class Solution:
    def trap(self, h: List[int]) -> int:
        l=0
        r=len(h)-1
        lmax=h[l]
        rmax=h[r]
        w=0
        while l<r:
            if lmax< rmax:
                l+=1
                lmax=max(lmax,h[l])
                w+=lmax-h[l]
            else:
                r-=1
                rmax=max(rmax,h[r])
                w+=rmax-h[r]
        return w