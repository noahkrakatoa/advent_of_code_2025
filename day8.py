# format list of coords
# make dictionary of all pairs
# sort by straight line distance

with open("day8.txt") as f:
    lines = f.readlines()

coords = [tuple([int(l[:-1].split(',')[n]) for n in range(3)]) for l in lines]
combos = {(coords[n], coords[m]): sum([(coords[n][x] - coords[m][x]) ** 2 for x in range(3)]) ** 0.5 for n in range(len(coords)) for m in range(n + 1, len(coords))}
circuits = [[c] for c in coords]
answer = 1

for c in sorted(combos.items(), key=lambda item: item[1]):
    for i in range(len(circuits)):
        if c[0][0] in circuits[i]:
            n = i
            break

    for i in range(len(circuits)):
        if c[0][1] in circuits[i]:
            m = i
            break
    
    if n != m:
        for coord in circuits[m]:
            circuits[n].append(coord)

        circuits.pop(m)
    
    if len(circuits) == 1:
        print(c[0][0][0] * c[0][1][0])
        break