class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dict={}
        l=0
        res=0
        maxfreq=0

        for r in range(len(s)):
            dict[s[r]]= 1 + dict.get(s[r],0)
            maxfreq= max(maxfreq, dict[s[r]])

            while (r-l+1) - maxfreq > k:
                dict[s[l]] -= 1
                l+=1
            
            res= max(res, r-l+1)
            

        return res
            
        