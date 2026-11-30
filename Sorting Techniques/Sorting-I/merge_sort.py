# merge two sorted arraysw
a = [5, 6, 7, 11, 12, 13]
b = [5, 6, 7, 11, 12]

c = []
d = 0
e = 0

while d < len(a) and e < len(b):

    if a[d] < b[e]:
        c.append(a[d])
        d += 1
    else:
        c.append(b[e])
        e += 1

while d < len(a):
    c.append(a[d])
    d += 1

while e < len(b):
    c.append(b[e])
    e += 1

print(c)


# merge sort / devide and merge sort
def show(arr):
  if len(arr) <= 1:
    return arr
  mid = len(arr)//2
  left =arr[:mid]
  right= arr[mid:]
  print(left, right)
  left = show(left)
  right = show(right)
  return display(left, right)
def display(left, right):
  arr = []
  d = 0
  e = 0
  for i in range(len(left)+len(right)):
    if d < len(left) and e <len(right):
      if left[d] < right[e]:
        arr.append(left[d])
        d+=1
      else:
        arr.append(right[e])
        e+=1
  while d <len(left):
    arr.append(left[d])
    d+=1
  while e< len(right):
    arr.append(right[e])
    e+=1
  return arr
res = show([1,4,2,7,2,9,1])
print(res)