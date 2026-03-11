# any time the click causes the dial to point to 0
# the dial is numbered 0 - 99
# dial starts at 50

dial = 50
count = 0

with open("input1.txt", "r") as f:
    for line in f:
        line = line.strip()
        direction = line[0]
        distance = int(line[1:])

        for _ in range(distance):
            if direction == "R":
                dial = (dial + 1) % 100
            else:
                dial = (dial - 1) % 100

            if dial == 0:
                count += 1

print(count)
