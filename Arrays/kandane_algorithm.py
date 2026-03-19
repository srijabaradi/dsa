# Problem: Maximum Subarray Sum (Kadane's Algorithm)
# Platform: LeetCode / Striver
# Approach: Greedy (Kadane's Algorithm)
# Idea: At each index, decide whether to extend current subarray or start new
# Time Complexity: O(n)
# Space Complexity: O(1)
from ast import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxi = float('-inf')
        sum = 0
        for i in range(len(nums)):
            sum += nums[i]
            if sum > maxi:
                maxi = sum
            if sum < 0:
                sum = 0
        return maxi
