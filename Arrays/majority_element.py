# Problem: Majority Element
# Platform: LeetCode / Striver
# Approach: HashMap (Frequency Count)
# Idea: Count occurrences and return element appearing more than n/2 times
# Time Complexity: O(n)
# Space Complexity: O(n)
from ast import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        n = len(nums)
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
            if freq[num] > n // 2:
                return num
