# Problem: Next Permutation
# Platform: LeetCode / Striver
# Approach: Array Manipulation
# Idea:
# 1. Find first decreasing element from right
# 2. Swap with next greater element
# 3. Reverse remaining array
# Time Complexity: O(n)
# Space Complexity: O(1)
from ast import List


class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]

        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
