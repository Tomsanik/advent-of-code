ss = list("roygbv")

with open("input") as f:
    path = f.readline().strip()

s = 'r'
leng = 0
for p in path:
    i = ss.index(s)
    j = ss.index(p)
    if i == j:
        l = 6
    else:
        l = (j - i + 6) % 6
    leng += l
    s = p
print(leng)