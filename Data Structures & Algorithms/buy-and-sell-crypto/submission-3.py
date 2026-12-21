class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        buy = 0
        sell = 1

        while sell < len(prices):
            curr = prices[sell] - prices[buy]
            profit = max(curr, profit)
            if  curr <= 0:
                buy = sell
            sell+=1

        return profit

            