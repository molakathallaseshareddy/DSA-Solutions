# greed = [3, 1]
# siz = [2, 1]
# greed = sorted(greed)
# siz = sorted(siz)
# l = 0
# r = 0
# count = 0
# n = len(siz)
# while l < n:
#     if siz[l] >= greed[r]:
#         count += 1
#         l+= 1
#         r+=1
#     else:
#         l +=1
# print(count)

# # practice 2
# s = greed + siz
# s.sort()
# print(s)
# if len(s)// 2 == 0:
#     a= len(s)//2
#     value = (s[a] +s[a-1])/2
# else:
#     a = len(s)//2
#     value = s[a]/2

nums = [2,2,1]
a = nums[1]
hash_map = [0]*13
for i in nums:
    hash_map[i] = hash_map[i]+1
print(a)
print(hash_map)