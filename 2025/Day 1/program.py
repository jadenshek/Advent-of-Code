
def setup(filePath="input.txt"):
    with open(filePath) as f:
        lines = f.read().splitlines()
    total = 50
    return lines, total


def part_one(filePath="input.txt"):
    lines, total = setup(filePath)
    pwd = 0
    for line in lines:
        direction = 1 if line[0] == "L" else -1

        number = int(line[1:]) % 100
        total += direction * number

        position = (100 - (total % 100))
        if position % 100 == 0:
            pwd += 1
    print(pwd)

def part_two(filePath="input.txt"):
    lines, total = setup(filePath)
    pwd = 0
    for line in lines:
        direction = 1 if line[0] == "L" else -1

        number = int(line[1:])
        total += direction * (number )
        print(pwd, total, number)
        pwd += number // 100

        position = (100 - (total % 100))
        if position % 100 == 0:
            pwd += 1
    print(pwd)

part_one()
part_two("sampleInput.txt")

with open('input.txt') as f:
    lines = [
        int(line.strip().replace('L', '-').replace('R', ''))
        for line in f if line.strip()
    ]

counter = 50
part1 = 0
part2 = 0
for value in lines:
    old = counter
    passes = 0
    intermediate = counter + value

    ### check for increment
    ### if positive we need to check how many times we crossed 0 from the previous iteration
    ### -1 ensures we don't double count if we arrive at a 100's multiple
    ### if negative means we decremented, just flip the substraction and remove the -1 because of the floor (// 100)
    ### max to ensure 0 passes when no cross is done
    if value > 0:
        passes = max(0, (intermediate - 1) // 100 - (old - 1) // 100)
    elif value < 0:
        passes = max(0, (old) // 100 - (intermediate) // 100)
    else:
        passes = 0

    counter = intermediate % 100
    part1 += (counter == 0)
    part2 += passes

print("part 1 %d part 2 %d" % (part1, part2))