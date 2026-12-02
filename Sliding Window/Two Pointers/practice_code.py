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

#for loop solution

arr = [2, 4, 3, 9, 5, 3, 2, 1, 10]
l = 0
r = 0
k = 14
n = len(arr)
sum = 0
maxln = 0
for r in range(n):
  sum += arr[r]
  while sum > k:
    sum -= arr[l]
    l+=1
  if sum <= k:
    maxln = max(maxln, r-l+1)
  r+=1
print(maxln)