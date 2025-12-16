# get position of entrance
# iterate through all other lines
# count splits

with open("day7.txt") as f:
    lines = f.readlines()

for i in range(len(lines[0])):
    if lines[0][i] == 'S':
        beams = {i: 1}
        break

b2 = {}

for l in lines[1:]:
    for b in beams:
        if l[b] == '^':
            if b - 1 in b2:
                b2[b - 1] += beams[b]
            else:
                b2[b - 1] = beams[b]
            if b + 1 in b2:
                b2[b + 1] += beams[b]
            else:
                b2[b + 1] = beams[b]
        else:
            if b in b2:
                b2[b] += beams[b]
            else:
                b2[b] = beams[b]
    beams = b2.copy()
    b2 = {}

splits = sum([beams[b] for b in beams])

print(splits)