class Solution:
    def isPalindrome(self, s: str) -> bool:
        l_ptr=0
        r_ptr=len(s)-1
        
        while r_ptr>l_ptr:
            if s[l_ptr].isalnum()==False:
                l_ptr+=1
                continue

            if s[r_ptr].isalnum()==False:
                r_ptr-=1
                continue
            

            if s[l_ptr].lower()!=s[r_ptr].lower():
                return False

            l_ptr+=1
            r_ptr-=1

        return True