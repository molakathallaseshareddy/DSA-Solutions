# Brute force solution

stg = 'abcdeabdcab'
max_count = 0
n = len(stg)
for i in range(n):
  s = ''
  c = 0
  for j in range(i, n):
    if stg[j] in s:
      break
    c+=1
    s += stg[j]
  max_count = max(max_count, c)
print(max_count)

# Leetecode solution
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_count = 0
        for i in range(len(s)):
            stg = ''
            c = 0
            for j in range(i,len(s)):
                if s[j] in stg:
                    break
                stg += s[j]
                c+=1
            max_count = max(max_count, c)
        return max_count

# Sliding Window solution
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_count = 0
        stg = ''
        r = 0
        while r < len(s):
            if s[r] in stg:
                stg = stg[1:]
                continue
            stg += s[r]
            r+=1
            c = len(stg)
            max_count = max(max_count, c)
        return max_count