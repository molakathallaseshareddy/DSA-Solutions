# # Usig Kadane's Algorithm to find the maximum subarray sum in a given list of integers.
# # using brute force approach to find the maximum subarray sum in a given list of integers.
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_value = -10
        for i in range(len(nums)):
            v = 0
            for j in range(i, len(nums)):
                v += nums[j]
                max_value = max(v, max_value)
        return max_value

# Kadane's solution 2
arr = [-2, -3, 4, -1, -2, 1, 5, -3]
max_sum = arr[0]
cur_sum = arr[0]
for i in range(1, len(arr)):
    cur_sum = max(arr[i], arr[i]+cur_sum)
    max_sum = max(max_sum, cur_sum)
print(max_sum)