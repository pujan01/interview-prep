class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = float("inf")
        res = 0
        for price in prices:
            mini = min(mini, price)
            res = max(res, price - mini)
        return res