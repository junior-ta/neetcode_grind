class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        memory=set()
        for num in nums:
            memory.add(num)

        longest=0
        curr=0
        for i in range(len(nums)):
            count=0
            if longest>=len(nums):
                return longest

            if nums[i]+longest in memory:
                while nums[i]+curr in memory:
                    count+=1
                    curr+=1
                curr=0

            longest=max(longest,count)
            

        return longest