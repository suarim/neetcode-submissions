class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h={}
        for i,j in enumerate(nums):
            if target-j in h:
                return [h[target-j],i]
            h[j]=i
        return [0,1]