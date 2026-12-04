# Jump Game

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        r = 0
        j = 0
        while j < len(nums):
            if j > r:
                return False
            r = max(r, j+nums[j])
            j += 1
        return True
