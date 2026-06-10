class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = {l:s.count(l) for l in set(s) }
        dict_t = {letter:t.count(letter) for letter in set(t) }
        return(dict_s == dict_t)