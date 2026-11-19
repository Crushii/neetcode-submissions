class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        frequency  = Counter(nums)

        sorted_frequency = sorted(frequency , key = frequency.get , reverse=True)

        return sorted_frequency[:k]


