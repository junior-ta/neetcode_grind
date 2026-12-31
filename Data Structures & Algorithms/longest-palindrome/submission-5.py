class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts={}
        res=0

        for i in range(len(s)):
            counts[s[i]]= counts.get(s[i], 0) + 1
            if counts[s[i]]%2 == 0:
                res+=2

        return res+1 if len(s)>res else res
        