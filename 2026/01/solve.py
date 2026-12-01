import collections
counts = collections.defaultdict(int)

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        n = line.strip()
        counts[n] += 1

s = list(sorted(counts.items(), key=lambda item: item[1], reverse=True))
total = 1
for i in range(0,3):
    total *= int(s[i][0])
print(total)

s.reverse()
total = 1
for i in range(0,3):
    total *= int(s[i][0])
print(total)
