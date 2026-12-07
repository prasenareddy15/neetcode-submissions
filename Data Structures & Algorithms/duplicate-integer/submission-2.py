class Solution:
    from collections import defaultdict
    def hasDuplicate(self, nums: List[int]) -> bool:
        d= defaultdict()
        for i in nums:
            if i in d:
                return(True)
            else:
                d[i]=1
        return False

        