class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checklist= set()

        for i in range(len(nums)):
            if nums[i] in checklist:
                return True
            
            checklist.add(nums[i])

        return False


        