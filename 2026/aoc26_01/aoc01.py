import numpy as np

with open('input') as f:
    data = f.readlines()
data = [int(d) for d in data]

un = np.unique(data)
counts = [data.count(u) for u in un]
un = un[np.argsort(counts)]

# part I
k = np.prod(un[-3:])
print(k)

# part II
k = np.prod(un[:3])
print(k)


