class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=[]
        freq_dict={}
        for i in range(len(nums)):
            freq.append([])

        for num in nums:
            freq_dict[num]=freq_dict.get(num,-1) + 1
        for key in freq_dict:
            freq[freq_dict[key]].append(key)

        result=[]
        for i in range(len(freq)-1,-1,-1):
            for num in freq[i]:
                if len(result)==k:
                    return result

                result.append(num)

        return result
        

            
