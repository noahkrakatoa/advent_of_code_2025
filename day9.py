# get sorted pairs of coords
# check for coords in rect
# check for lines through rect

with open("day9.txt") as f:
    lines = f.readlines()

coords = [tuple([int(l[:-1].split(',')[n]) for n in range(2)]) for l in lines]
combos = sorted({(coords[n], coords[m]): (abs(coords[n][0] - coords[m][0]) + 1) * (abs(coords[n][1] - coords[m][1]) + 1) for n in range(len(coords)) for m in range(n + 1, len(coords))}.items(), key=lambda item: item[1], reverse=True)

for c in combos:
    inside = True
    for i in range(len(coords)):
        xmin = min([c[0][n][0] for n in range(2)])
        xmax = max([c[0][n][0] for n in range(2)])
        ymin = min([c[0][n][1] for n in range(2)])
        ymax = max([c[0][n][1] for n in range(2)])

        x1 = coords[i][0]
        y1 = coords[i][1]
        x2 = coords[(i + 1) % len(coords)][0]
        y2 = coords[(i + 1) % len(coords)][1]

        if xmin < x1 < xmax and ymin < y1 < ymax:
            inside = False
            break
        elif x1 == x2 and xmin < x1 < xmax:
            if min([y1, y2]) <= ymin and ymax <= max([y1, y2]):
                inside = False
                break
        elif y1 == y2 and ymin < y1 < ymax:
            if min([x1, x2]) <= xmin and xmax <= max([x1, x2]):
                inside = False
                break

    if inside:
        print(c[1])
        break