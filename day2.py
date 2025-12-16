# splice line into ranges
# interate over ranges
# add doubles to total

with open("day2.txt") as f:
    l = f.readline().split(',')

z = 0

for r in l:
    for n in range(int(r.split('-')[0]), int(r.split('-')[1]) + 1):
        for m in range(1, int(len(str(n)) / 2) + 1):
            g = True
            if len(str(n)) % m == 0:
                for o in range(m, len(str(n)) - m + 1, m):
                    if str(n)[o - m:o] != str(n)[o: o + m]:
                        g = False
                        break
                if g == True:
                    z += n
                    break
                
print(z)