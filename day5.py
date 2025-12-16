# separate ranges and IDs
# iterate through all ranges for each ID
# count total fresh ingrediants

with open("day5.txt") as f:
    l = f.readlines()

i = 0
l2 = []

for n in range(len(l)):
    l[n] = l[n][:-1]
    l[n] = l[n].split('-')
    l[n] = [int(l[n][0]), int(l[n][1])]

while True:
    l2 = l.copy()
    for m in range(len(l)):
        b = False
        for o in range(m + 1, len(l)):
            if l[o][0] <= l[m][1] and l[o][1] >= l[m][0]:
                if l[o][0] < l[m][0]:
                    l[m][0] = l[o][0]
                if l[o][1] > l[m][1]:
                    l[m][1] = l[o][1]
                l.pop(o)
                b = True
                break
        if b:
            break
    if l == l2:
        break

for r in l:
    i += r[1] - r[0]
    i += 1

print(i)