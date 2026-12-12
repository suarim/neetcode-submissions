from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h=Counter(nums)
        res=[]
        count =[[] for _ in range(len(nums) + 1)]

        for i,j in h.items():
            count[j].append(i)
        for i in range(len(count)-1,-1,-1):
            if count[i]==[]:
                continue
            else:
                res.extend(count[i])
                if len(res)==k:
                    return res
        return [0,1]
        