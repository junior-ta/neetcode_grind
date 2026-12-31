class Solution:
    def longestPalindrome(self, s: str) -> int:
        letters= {}
        count=0
        odd_signal=0
        for i in range(len(s)):
            letters[s[i]]= letters.get(s[i], 0) + 1

        for k, v in letters.items():
            if v%2==0:
                count+=v
            else:
                count+= (v-1)
                odd_signal=1

        return count+1 if odd_signal else count
        