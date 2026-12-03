def main():
    # read to grid, # = tree, . = ground
    with open("input.in") as f:
        grid = [list(line.strip()) for line in f if line.strip()]

    rows = len(grid)
    cols = len(grid[0])

    part1 = 0
    # first part, counting squares

    for row in range(rows):
        # gather cols in this row that have a tree
        trees = [col for col in range(cols) if grid[row][col] == '#']

        # every pair of trees in this row is a possible square edge
        for i in range(len(trees)):
            for j in range(i + 1, len(trees)):
                a = trees[i]
                b = trees[j]

                dist = b - a # square edge length

                # bottom edge calculation
                if row + dist >= rows:
                    break

                if grid[row + dist][a] == '#' and grid[row + dist][b] == '#':
                    part1 += 1

    part2 = 0
    # second part, instead of calculating straight edges we can calculate slanted edges
    # by subtracting 2 coords instead of 1
    trees = set()  # make sure we don't count duplicate squares
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == '#':
                trees.add((row, col))

    # try every pair of trees as one edge of a square, then look below accordingly
    for (row1, col1) in trees:
        for (row2, col2) in trees:
            dist_row = row2 - row1 # a and b
            dist_col = col2 - col1 

            if dist_col <= 0 or dist_row < 0:
                continue

            # check 90-degree edges
            corner_c = (row2 + dist_col, col2 - dist_row)
            corner_d = (row1 + dist_col, col1 - dist_row)

            # it's impossible for a valid tree square to have area outside of the board because
            # both tree squares and the board are convex figures
            if corner_c in trees and corner_d in trees:
                part2 += 1


    with open("output.out", "w") as out:
        out.write(f"Part 1: {part1}\n")
        out.write(f"Part 2: {part2}\n")


if __name__ == "__main__":
    main()
