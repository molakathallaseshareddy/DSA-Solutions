# # 4*4 patterns

# for i in range(4):
#     for j in range(4):
#         print('*', end='\t')
#     print()
    
# # Pattern 1

# for i in range(4):
#     for j in range(i+1):
#         print('*', end='\t')
#     print()
    
# # Pattern 2

# for i in range(4):
#     for j in range(4, i, -1):
#         print("*", end = '\t')
#     print()

# pattern 3

for i in range(5):
    n = 5 - i
    for j in range(5):
        if j >= n:
            print('*', end = '\t')
    print()