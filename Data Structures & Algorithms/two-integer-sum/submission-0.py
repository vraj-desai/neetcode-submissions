from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comps = defaultdict(int)
        for i in range(len(nums)):
            comp = target-nums[i]
            if comp in comps:
                return [comps[comp], i]
            comps[nums[i]] = i
        