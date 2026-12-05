# Usig Kadane's Algorithm to find the maximum subarray sum in a given list of integers.
# using brute force approach to find the maximum subarray sum in a given list of integers.
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_value = -10
        for i in range(len(nums)):
            v = 0
            for j in range(i, len(nums)):
                v += nums[j]
                max_value = max(v, max_value)
        return max_value
        