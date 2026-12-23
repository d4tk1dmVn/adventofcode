import sys
from itertools import product

COLORS_TO_INTS = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}

COLOR_MAPPING = {
    "r": [6,1,2,3,4,5],
    "o": [5,6,1,2,3,4],
    "y": [4,5,6,1,2,3],
    "g": [3,4,5,6,1,2],
    "b": [2,3,4,5,6,1],
    "v": [1,2,3,4,5,6]
}

def read_input(filename):
    with open(filename, 'r') as file:
        return [line.strip() for line in file][0]

def get_colors_distance(current, next): 
    return COLOR_MAPPING[current][COLORS_TO_INTS[next]]

def part_one(colors):
    total_distance = 0
    current_color = "r"
    for next_color in colors:
        total_distance += get_colors_distance(current_color, next_color)
        current_color = next_color
    return total_distance

def part_two(colors):
    counts = {}
    for char in colors:
        if char not in counts: counts[char] = 0
        counts[char] += 1
    max_order = ["r", "v", "b", "g", "y", "o"]
    rearranged_colors = ''.join([c * counts[c] if c in counts else "" for c in max_order])
    return part_one(rearranged_colors)

def main():
    colors = read_input(sys.argv[1])
    print(part_one(colors))
    print(part_two(colors))

if __name__ == "__main__":
    main()
