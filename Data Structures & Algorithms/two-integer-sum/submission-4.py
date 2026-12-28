class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        seen= {}

        for i in range(len(nums)):
            difference= target - nums[i]

            if difference in seen.keys():
                return [seen[difference], i]
            else:
                if nums[i] not in seen.keys():
                    seen[nums[i]] = i
                    
        return[]