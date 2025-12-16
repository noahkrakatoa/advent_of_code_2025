# find max ten's place value
# find max one's place value
# add up all values

with open("day3.txt") as f:
    l = f.readlines()

m = 0

for b in l:
    o = 0
    p = -12
    for x in range(12):
        n = max(b[o:p])
        m += int(n) * 10 ** (11 - x)
        for i in range(o, len(b)):
            if b[i] == n:
                o = i + 1
                p += 1
                break

print(m)