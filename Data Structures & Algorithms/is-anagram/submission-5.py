class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        len_s=len(s)
        len_t=len(t)
        
        if len_s!=len_t:
            return False

        dict_s={}
        dict_t={}
        for i in range(len(s)):
            dict_s[s[i]]=dict_s.get(s[i],1) + 1
            dict_t[t[i]]=dict_t.get(t[i],1) + 1

        if dict_s!=dict_t:
            return False

        return True