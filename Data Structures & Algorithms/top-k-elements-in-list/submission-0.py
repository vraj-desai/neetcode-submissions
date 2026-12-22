class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = Counter(nums)
        return sorted(freqs, key=freqs.get, reverse=True)[:k]
