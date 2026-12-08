class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for i in strs:
            p="".join(sorted(list(i)))
            if p in d:
                d[p].append(i)
            else:
                d[p]=[i]
        l=[]
        for i,n in d.items():
            l.append(n)
        return(l)
        