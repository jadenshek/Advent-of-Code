

def readInput(filePath):
    with open(filePath, 'r') as f:
        return [int(line.strip()) for line in f.readlines()]


def countOccurences(ids):
    counting = {}
    for id in ids:
        counting[id] = counting.get(id, 0) + 1
    return counting

# Writing a insertionSort on count from scratch
def insertionSort(counting):

    items = list(counting.items())
    length = len(items)
    for i in range(1,length):
        containerId, count = items[i]
        j = i-1

        while j >= 0 and items[j][1] > count:
            #swap
            items[j+1] = items[j]
            j -= 1

        items[j+1] = (containerId,count)
    return items

def part_one(counting, n = 3):
    length = len(counting)
    most_common = counting[length-n: length]
    total = 1
    for (id,_) in most_common:
        total *= id
    return total

def part_two(counting,n = 3):
    least_common = counting[:n]
    total = 1
    for (id,_) in least_common:
        total *= id
    return total

ids = readInput('input.txt')
counting = countOccurences(ids)
sortedOccurences = insertionSort(counting)

print(part_one(sortedOccurences))
print(part_two(sortedOccurences))
