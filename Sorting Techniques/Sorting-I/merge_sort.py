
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
