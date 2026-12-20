# # Check if the Array is Sorted I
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
    
# Count Odd Numbers in an Array

class Solution:
    def countOdd(self, arr, n):
        # Your code goes here
        count = 0
        for i in range(n):
            if arr[i] % 2 != 0:
                count += 1
        return count
if __name__ == "__main__":
    s = Solution()
    result = s.countOdd([1, 2, 3, 4, 5], 5)
    print(result)


# Sum of Array Elements

class Solution:
    def sum(self,arr, n):
        total_sum = 0
        for i in range(n):
            total_sum += arr[i]
        return total_sum
if __name__ == "__main__":
    s = Solution()
    result = s.sum([1, 2, 3, 4, 5], 5)
    print(result)
    
class Solution:
    def sum(self, arr, n):
        total_sum = 0
        for i in range(n+1):
            total_sum += arr[i]
        return total_sum
if __name__ == "__main__":
    s = Solution()
    result = s.sum([1, 2, 3, 4, 5], 5)
    print(result)