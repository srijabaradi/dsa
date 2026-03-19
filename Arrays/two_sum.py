# Problem: Two Sum
# Platform: LeetCode / Striver
# Idea: Store visited numbers in hashmap and check complement
# Approach: HashMap
# Time Complexity: O(n)
# Space Complexity: O(n)
class Solution:
    def twoSum(self, nums, target):
        x = {}
        for i in range(len(nums)):
            y = target-nums[i]
            if y in x:
                return [x[y], i]
            x[nums[i]] = i
        return [-1, -1]
