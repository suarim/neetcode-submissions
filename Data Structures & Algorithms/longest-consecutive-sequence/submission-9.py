class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        maxl=0

        for i in range(len(nums)):
            if nums[i]-1 not in numset:
                l=0
                p=nums[i]
                while p in numset:
                    l+=1
                    p+=1
                maxl=max(maxl,l)
        return maxl
