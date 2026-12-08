class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=defaultdict(list)
        for i in strs:
            p="".join(sorted(i))
            d[p].append(i)
        l=list(d.values())
        return(l)