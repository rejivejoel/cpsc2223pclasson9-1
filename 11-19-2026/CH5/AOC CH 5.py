# Student Names: Josue R, Max You, Joel Rejive
# Student ID: 883464604
# Section: 07
# Assignment: Advent of Code Day 2 Challenge 5

with open("codes.txt", "r") as file:
    lines = file.read().strip().split("\n")

ranges = []
ingredients = []

reading_ingredients = False

for line in lines:
    if line == "":
        reading_ingredients = True
    elif reading_ingredients:
        ingredients.append(int(line))
    else:
        start, end = line.split("-")
        ranges.append((int(start), int(end)))

count = 0

for ingredient in ingredients:
    for start, end in ranges:
        if start <= ingredient <= end:
            count += 1
            break

print(count)