class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        k=list(s)
        k.sort()
        p=list(t)
        p.sort()
        if len(s)!=len(t):
            return False
        for i in range(len(s)):
            if (p[i]!=k[i]):
                print(p,k)
                return( False)
        return( True)
    
        