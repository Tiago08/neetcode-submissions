class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs: return ""
        
        start = strs[0]
        res = ""
        for s in range(len(start)):
            char = start[s]
            for w in strs[1:]:
                if s == len(w) or w[s] != char:
                    return res
            res += char

        return res