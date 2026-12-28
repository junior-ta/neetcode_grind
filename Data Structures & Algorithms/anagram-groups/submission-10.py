class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen= defaultdict(list)

        for str in strs:
            chars=[0]*26
            for char in str:
                chars[ord(char) - ord('a')]+=1

            seen[tuple(chars)].append(str)

        return list(seen.values())