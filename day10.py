# dictionaries
# don't
# work

with open("day10.txt") as f:
    lines = f.readlines()

lights = {}
answer = 0

for i in range(len(lines)):
    lines[i] = lines[i].split()
    indicator = lines[i][0][1:-1]

    while True:
        if indicator in lights:
            indicator += '.'
        else:
            break

    lights[indicator] = [tuple([int(s) for s in l[1:-1].split(',')]) for l in lines[i][1:-1]]

for l in lights:
    n = 0
    combos = [[lights[l][j]] for j in range(len(lights[l]))]
    while True:
        m = n
        combos2 = []
        if n == 0:
            combos2 = combos.copy()
        else:
            for c in combos:
                if m >= len(lights[l]):
                    m = n
                for b in lights[l][m:]:
                    combos2.append(c + [b])
                m += 1
        for c2 in combos2:
            buttons = {}
            valid = True
            for b2 in c2:
                for l2 in b2:
                    if l2 in buttons:
                        buttons[l2] += 1
                    else:
                        buttons[l2] = 1
            for i in range(len(l)):
                if l[i] == '.':
                    if i in buttons:
                        if buttons[i] % 2 == 1:
                            valid = False
                            break
                else:
                    if i not in buttons:
                        valid = False
                        break
                    else:
                        if buttons[i] % 2 == 0:
                            valid = False
                            break
            if valid:
                answer += len(c2)
                break

        if valid:
            break
        else:
            n += 1
            combos = combos2.copy()

print(answer)