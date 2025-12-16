# iterate through columns
# determine and do operation
# add to total

with open("day6.txt") as a:
    b = a.readlines()

c = 0
d = 0

for e in range(len(b[-1])):
    f = ''

    if b[-1][e] != ' ':
        c += d
        g = b[-1][e]

        if g == '+':
            d = 0
        else:
            d = 1

    for h in range(len(b) - 1):
        f += b[h][e]

    if not f.isspace():
        if g == '+':
            d += int(f)
        else:
            d *= int(f)

print(c)