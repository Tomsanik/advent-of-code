import numpy as np

with open('input') as f:
    data = f.readlines()
data = [int(d) for d in data]

data.sort()
un = np.unique(data)

counts = []
for u in un:
    counts.append(data.count(u))

un = un[np.argsort(counts)]
print(un)

# part I
k = 1
for u in un[-3:]:
    print(u)
    k *= u
print(k)

# part II
k = 1
for u in un[:3]:
    print(u)
    k *= u
print(k)


