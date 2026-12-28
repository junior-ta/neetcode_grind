class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output=[1 for _ in range(len(nums))]
        
        for i in range(len(nums)):
            j=0
            while j<len(nums):
                if j!=i:
                    output[j]*=nums[i]
                
                j+=1

        return output
        