trees = []
count = 0

with open("test.txt", "r", encoding="utf-8") as file:
    x, y = 0, 0
    for line in file:

        y = 0
        for c in list(line.strip()):
            if c == "#":
                trees.append((x, y))
            y += 1
        x += 1

x_max = x
y_max = y

extras = 0

for x in range(0, x_max):
    for y in range(0, x_max):
        # look for a tree here
        if (x, y) in trees:
            # now scan squares
            width = x_max - x
            for size in range(1, width): # max space remaining
                if (x + size, y) in trees and (x + size, y + size) in trees and (x, y + size) in trees:
                    count += 1
                # for rotated bullshit
                for l in range(1, width - 1):
                    if (x + l, y + (width - l)) in trees:

print("Tree squares ", count)
