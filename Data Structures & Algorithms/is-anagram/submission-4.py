class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        dic1 = {}
        dic2 = {}

        for l in s:
            if l in dic1:
                dic1[l] += 1
            else:
                dic1[l] = 1
                
        for l in t:
            if l in dic2:
                dic2[l] += 1
            else:
                dic2[l] = 1
                
        return dic1 == dic2