# Problem: Best Time to Buy and Sell Stock
# Platform: LeetCode / Striver
# Approach: Greedy
# Idea: Track minimum price so far and calculate max profit at each step
# Time Complexity: O(n)
# Space Complexity: O(1)
from ast import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = float('inf')
        profit = 0

        for num in prices:
            if num < mini:
                mini = num
            else:
                profit = max(profit, num - mini)

        return profit
