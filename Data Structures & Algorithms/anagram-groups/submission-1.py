from collections import defaultdict,Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        gr = defaultdict(list)
        for s in strs:
            key = tuple(sorted(s))
            gr[key].append(s) 
        return list(gr.values())

        