# Maximum Points You Can Obtain from Cards

class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        max_points = 0
        sum = 0
        for i in range(k):
            sum+=cardPoints[i]
        max_points = sum
        for j in range(k-1, -1, -1):
            sum -= cardPoints[j]
            sum += cardPoints[j-k]
            max_points = max(max_points, sum)
        return max_points