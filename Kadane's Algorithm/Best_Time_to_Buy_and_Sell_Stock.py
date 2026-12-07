# # Best Time to Buy and Sell Stock

# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         profit = 0
#         for i in range(len(prices)):
#             for j in range(i,len(prices)):
#                 value = prices[j] - prices[i]
#                 if 0 < value:
#                     profit = max(value, profit)
#         return profit
        
arr = [7, 4, 0, 3]
k = 9
n = 4
value = sum(arr)
for i in range(1, k):
    s = 0
    for j in arr:
        s += i ^j
    if s > value:
        value = s
print(value)
