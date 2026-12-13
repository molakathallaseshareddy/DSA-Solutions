for i in range(5):
    for j in range(5):
        for k in range(5):
            if j == 0 or j == 4 or i == 0 or i == 4:
                print('*', end = '\t')
            else:
                print(' ', end = '\t')
    print()