# Student Names: Josue R, Max You, Joel Rejive
# Student ID: 883464604
# Section: 07
# Assignment: Advent of Code Day 2 Challenge 4

with open("codes.txt", "r") as file:
    grid = [line.strip() for line in file if line.strip()]

rows = len(grid)
cols = len(grid[0])

count = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '@':
            adjacent = 0

            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    nr = r + dr
                    nc = c + dc

                    if dr == 0 and dc == 0:
                        continue

                    if 0 <= nr < rows and 0 <= nc < cols:
                        if grid[nr][nc] == '@':
                            adjacent += 1

            if adjacent < 4:
                count += 1

print(count)