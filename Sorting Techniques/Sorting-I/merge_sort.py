
a = [12, 11, 13, 5, 6, 7]
b = [5, 6, 7, 11, 12]

c = []
d = 0
e = 0

for i in range(len(a) + len(b)):

    if d < len(a) and e < len(b):

        if a[d] < b[e]:
            c.append(a[d])
            d += 1
        else:
            c.append(b[e])
            e += 1

    elif d < len(a):
        c.append(a[d])
        d += 1

    elif e < len(b):
        c.append(b[e])
        e += 1

print(c)
