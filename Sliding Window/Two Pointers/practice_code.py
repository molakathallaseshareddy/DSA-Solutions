arr = [2, 5, 1, 7, 10]
k =14
n = len(arr)
l = 0
r = 0
sum = 0
maxln = 0
while(r < n):
  sum = sum+arr[r]
  if sum > k:
    sum = sum -arr[l]
    l+=1
  if sum <= k:
    maxln = max(maxln, r-l+1)
  r+=1
print(maxln)