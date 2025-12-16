# list of all directions
# add or subtract all distances
# check position

with open("day1.txt") as f:
    l = f.readlines()

n = 50
m = 0

for d in l:
    if d[0] == 'L':
        for _ in range(int(d[1:])):
            n -= 1
            if n == 0:
                m += 1
            elif n == -1:
                n = 99
    else:
        for _ in range(int(d[1:])):
            n += 1
            if n == 100:
                n = 0
                m += 1

print(m)