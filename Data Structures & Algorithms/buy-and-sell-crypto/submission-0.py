class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cp = prices[0]
        maxProfit = 0

        for i in range(1, len(prices)):
            profit = prices[i] - cp
            maxProfit = max(maxProfit, profit)

            cp = min(cp, prices[i])

        return maxProfit