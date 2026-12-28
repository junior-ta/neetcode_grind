class Solution:
    def isValid(self, s: str) -> bool:

        pairs={']':'[', ')':'(', '}':'{',}
        stack=[]

        for char in s:
            if char in pairs.values():
                stack.append(char)
            else:
                if len(stack)==0 or pairs[char]!=stack.pop():
                    return False

        return len(stack)==0
        