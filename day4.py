# function to determine accessibility
# iterate over grid
# count rolls

with open("day4.txt") as f:
    l = f.readlines()

p = 0
q = 0

def access(l, m, n):
    o = 0

    if n != len(l[m]) - 1 and l[m][n + 1] == '@':
        o += 1
    if m != 0 and n != len(l[m]) - 1 and l[m - 1][n + 1] == '@':
        o += 1
    if m != 0 and l[m - 1][n] == '@':
        o += 1
    if m != 0 and n != 0 and l[m - 1][n - 1] == '@':
        o += 1
    if n != 0 and l[m][n - 1] == '@':
        o += 1
    if m != len(l) - 1 and n != 0 and l[m + 1][n - 1] == '@':
        o += 1
    if m != len(l) - 1 and l[m + 1][n] == '@':
        o += 1
    if m != len(l) - 1 and n != len(l[m]) - 1 and l[m + 1][n + 1] == '@':
        o += 1
    
    if o < 4:
        return True
    else:
        return False

while True:
    for m in range(len(l)):
        for n in range(len(l[m]) - 1):
            if l[m][n] == '@' and access(l, m, n):
                l[m] = l[m][:n] + '.' + l[m][n + 1:]
                p += 1
    if p - q == 0:
        break
    q = p

print(p)