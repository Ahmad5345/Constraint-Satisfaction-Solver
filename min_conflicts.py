import random

#Define possible colors for each region
colors = ['Red', 'Green', 'Blue']

# Define neighboring regions
neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

regions = list(neighbors.keys())

color_assign = {}

for r in regions:
    color_assign[r] = random.choice(colors)

def same_assignments(region):
    count = 0
    for n in neighbors[region]:
        if color_assign[n] == color_assign[region]:
            count += 1
    return count

def solution(steps=2000):

    for i in range(steps):
        list_bad_regions = []
        for region in regions:
            if same_assignments(region) > 0:
                list_bad_regions.append(region)
        if len(list_bad_regions) == 0:
            break

        best = random.choice(colors)
        region = random.choice(list_bad_regions)
        min = float('inf')

        for c in colors:
            color_assign[region] = c
            current = same_assignments(region)
            if current < min:
                min = current
                best = c

        color_assign[region] = best



solution()
print(color_assign)








