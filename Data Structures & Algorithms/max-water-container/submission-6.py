class Solution:
    def maxArea(self, h: List[int]) -> int:
        l=0
        r=len(h)-1
        maxa=0
        while l<r:
            minl=min(h[l],h[r])
            area=minl*(r-l)
            if h[l]<=h[r]:
                l+=1
            else:
                r-=1
            maxa=max(maxa,area)
        return maxa