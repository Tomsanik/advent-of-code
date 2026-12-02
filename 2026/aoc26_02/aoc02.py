ss = "roygbv"

with open("input") as f:
    path = f.readline().strip()

s = 'r'
leng = 0
for p in path:
    i = ss.index(s)
    j = ss.index(p)
    if i == j:
        leng += 6
    else:
        leng += (j - i + 6) % 6
    s = p
print(leng)