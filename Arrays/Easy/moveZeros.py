# Move Zeroes

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in nums:
            if i == 0:
                nums.remove(i)
                nums.append(i)
        return nums
if __name__ == "__main__":
    s = Solution()
    result = s.moveZeroes([0, 1, 0, 3, 12])
    print(result)