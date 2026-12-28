class Solution:
    def hammingWeight(self, n: int) -> int:
        divisor= n
        count=0
        while divisor!=0:
            if divisor%2==1:
                count+=1

            divisor= divisor//2


        return count
        