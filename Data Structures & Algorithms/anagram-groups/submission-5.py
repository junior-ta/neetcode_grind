class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen={}

        for str in strs:
            chars=[0]*26
            for char in str:
                chars[ord(char) - ord('a')]+=1

            key= tuple(chars) 
            if key not in seen:
                seen[tuple(chars)] = []
            seen[tuple(chars)].append(str)

        return list(seen.values())