class Solution:
    def hammingWeight(self, n: int) -> int:
        count=0
        while n!=0: #while there are still 1s in n
            n= n & (n-1) #remove the rightmost 1
            count+=1

        return count
        