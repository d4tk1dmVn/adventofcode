import os, sys

def main():
    if len(sys.argv) < 2:
        sys.exit("input file argument missing")
    if len(sys.argv) < 3:
        sys.exit("time in seconds argument missing")
    if not sys.argv[2].isnumeric() or int(sys.argv[2]) < 1:
        sys.exit("time in seconds argument invalid")
    seconds = int(sys.argv[2])
    if not path.exists(sys.argv[1]):
        sys.exit(f"input file {sys.argv[1]} does not exist")
    reindeer = read_input(sys.argv[1])
    part_one_result = part_one(reindeer, seconds)
    print(f"for part one, the winning reindeer is {part_one_result[0]} with distance {part_one_result[1]}")
    part_two_result = part_two(reindeer, seconds)
    print(f"for part two, the winning reindeer is {part_two_result[0]} with {part_two_result[1]} points")

if __name__ == "__main__":
    main()
