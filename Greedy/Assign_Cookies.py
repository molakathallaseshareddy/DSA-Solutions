class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        max_count = 0
        left = 0
        right = 0
        g.sort()
        s.sort()
        while right < len(g) and left < len(s):
            if s[left] >= g[right]:
                max_count += 1
                left += 1
                right += 1
            else:
                left += 1
        return max_count
        