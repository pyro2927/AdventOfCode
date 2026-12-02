track = list("roygbv")

with open("test.txt", "r", encoding="utf-8") as file:
    for line in file:
        p = list(line.strip())

def process(program):
    position = 0

    distance = 0

    for step in program:
        loc = track.index(step)

        if position == loc:
            distance += len(track)
        elif loc > position:
            distance += (loc - position)
        elif loc < position:
            distance += len(track) - (position - loc)

        # always move to loc
        position = loc

    print(distance)
    
process(p)

# sort optimally
optimal = list("rvobyg")
p.sort(key=lambda x: optimal.index(x))

process(p)
