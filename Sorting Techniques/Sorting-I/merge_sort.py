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
def merge_sort(arr):
  if len(arr) <= 1:
    return arr
  mid = len(arr)//2
  left = arr[:mid]
  right = arr[mid:]
  left = merge_sort(left)
  right = merge_sort(right)
  return display(left, right)
def display(left, right):
  value1 = 0
  value2 = 0
  arr = []
  for i in range(len(left)+len(right)):
    if value1 < len(left) and value2 < len(right):
      if left[value1] < right[value2]:
        arr.append(left[value1])
        value1+=1
      else:
        arr.append(right[value2])
        value2+=1
  while value1 < len(left):
    arr.append(left[value1])
    value1+=1
  while value2 < len(right):
    arr.append(right[value2])
    value2+=1
  return arr
print(merge_sort([2, 4, 1, 3, 8, 4, 3, 2]))
