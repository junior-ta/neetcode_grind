class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=""
        for i in range(len(strs)):
            encoded= encoded + str(len(strs[i])) + "_" + strs[i]

        return encoded

    def decode(self, s: str) -> List[str]:
        decoded=[]

        i=0
        while i<len(s):
            #get length of the next string
            strlen=""
            while s[i]!="_":
                strlen+=s[i]
                i+=1
            
            #jump over the seperator
            i+=1

            #get the current string and jump over to the next string
            curr= s[i:(i + int(strlen))]
            i+=int(strlen)

            decoded.append(curr)

        return decoded

