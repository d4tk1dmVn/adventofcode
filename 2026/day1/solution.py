import sys
from functools import reduce

def read_input(filename):
    with open(filename, 'r') as file:
        return [int(line.strip()) for line in file]

def count_and_extract(ids, maximum):
    counts = {}
    result = []
    for id in ids:
        if id not in counts: counts[id] = 0
        counts[id] += 1
    for _ in range(3):
        id = max(counts, key=counts.get) if maximum else min(counts, key=counts.get)
        del counts[id]
        result.append(id)
    return reduce(lambda x, y: x * y, result)

def part_one(ids):
    return count_and_extract(ids, True)

def part_two(ids):
    return count_and_extract(ids, False)

def main():
    ids = read_input(sys.argv[1])
    print(part_one(ids))
    print(part_two(ids))

if __name__ == "__main__":
    main()
