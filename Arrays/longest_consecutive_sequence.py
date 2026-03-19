# Problem: Longest Consecutive Sequence
# Platform: LeetCode / Striver
# Approach: HashSet
# Idea: Start sequence only when (num - 1) is not present, then expand forward
# Time Complexity: O(n)
# Space Complexity: O(n)
from ast import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if num - 1 not in numSet:
                current = num
                count = 1

                while current + 1 in numSet:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest
