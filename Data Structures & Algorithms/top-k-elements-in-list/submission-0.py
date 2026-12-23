class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l=[]
        for i in range(len(nums)):
            if  nums[i] not in l and nums[i]==nums[i+k-1]:
                l.append(nums[i])
        return l
