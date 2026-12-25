class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        l=[]
        for num in nums:
            freq[num]=freq.get(num,0)+1
            if freq[num]==k:
                l.append(num)
        return l