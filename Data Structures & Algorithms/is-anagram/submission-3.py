class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        charset = {}

        for char in s:
            if char in charset.keys():
                charset[char] += 1
            else:
                charset[char] = 1

        for char in t:
            if char in charset.keys() and charset[char] != 0:
                charset[char] -= 1
            else:
                return False

        if 1 in charset.values(): return False

        return True

        