from collections import defaultdict,Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = defaultdict(list)
        for s in strs:
            signature = frozenset(Counter(s).items())
            grouped[signature].append(s)
        
        grouped_arr = []
        for group in grouped.values():
            grouped_arr.append(group)

        return grouped_arr

        