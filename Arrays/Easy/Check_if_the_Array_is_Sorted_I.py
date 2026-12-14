# Check if the Array is Sorted I
class Solution:
    def arraySortedOrNot(self, arr, n):
        for i in (n-1):
            if arr[i] > arr[i+1]:
                return False
        return True
if __name__ == "__main__":
    s = Solution()
    result = s.arraySortedOrNot([1, 2, 3, 4, 5], 5)
    print(result)