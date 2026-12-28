class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs={}
        buckets=[[] for _ in range(len(nums)+1)]

        for num in nums:
            freqs[num]= 1 + freqs.get(num, 0)

        for key,value in freqs.items():
            buckets[value].append(key)

        result=[]
        for bucket in range(len(buckets)-1, 0, -1):
            for num in buckets[bucket]:
                result.append(num)

                if len(result) == k:
                    return result

        return []
        
        

            
