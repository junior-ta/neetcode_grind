class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums))]
        freq_dict={}


        for num in nums:
            freq_dict[num]=freq_dict.get(num,-1) + 1

        for key,value in freq_dict.items():
            freq[value].append(key)

        result=[]
        for i in range(len(freq)-1,-1,-1):
            for num in freq[i]:
                if len(result)==k:
                    return result

                result.append(num)

        return result
        

            
