class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit=0
        
        for i in range(len(prices)):
            for j in range(i):
                if prices[i] - prices[j] > maxprofit:
                    maxprofit= prices[i] - prices[j]

        return maxprofit