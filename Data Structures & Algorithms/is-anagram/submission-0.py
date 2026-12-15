class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        if n == m:
            return sorted(s) == sorted(t)
        else:
            return False