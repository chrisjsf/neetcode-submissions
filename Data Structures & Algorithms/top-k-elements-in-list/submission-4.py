class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sorted(nums)
        l = []
        i=0
        for i in range(len(nums)):
            if i + k - 1 < len(nums):
                if nums[i] not in l and nums[i] == nums[i+k-1]:
                    l.append(nums[i])
        if len(l)==0:
            return nums        
        return l
            