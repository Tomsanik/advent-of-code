with open("input") as f:
    path = f.readline().strip()

counts = []
for s in "roygbv":
    counts.append(path.count(s))

leng = 0
idx = 0
while sum(counts) > 0:
    dist = 6
    while counts[idx] == 0:
        idx = (idx + 5) % 6
        dist -= 1
    leng += dist + 6*(counts[idx]-1)
    counts[idx] = 0
print('l=',leng)