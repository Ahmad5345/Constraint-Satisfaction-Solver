import turtle
from circuits import circuits
from Country_color import Country_color
from constraintS import ConstraintSatisfactionProblem
import random
import math
import time


def draw_graph(neighbors, solution):
    # Set up s
    s = turtle.Screen()
    s.setup(width=1000, height=900)
    s.setworldcoordinates(-500, -500, 500, 500)

    # Set up the turtle for drawing the graph
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

    # calculate the positon that each piece should be in for the least probaility of overalapping
    regions = list(neighbors.keys())
    number_of_regions = len(regions)
    radius = 400  # Radius of the circle
    positions = {}

    for i, region in enumerate(regions):
        angle = 2 * math.pi * i / number_of_regions  # Angle for each region
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        positions[region] = (x, y)

    # Function to draw a node (region)
    def draw_node(region, position, color):
        t.penup()
        t.goto(position)
        t.pendown()
        t.dot(50, color)  # Draw a dot of size 50 with the specified color
        t.penup()
        t.goto(position[0], position[1] - 10)
        t.write(region, align="center", font=("Arial", 12, "normal"))

    # Function to draw an edge between two nodes
    def draw_edge(start, end):
        t.penup()
        t.goto(start)
        t.pendown()
        t.goto(end)

    # Draw the nodes
    for region, position in positions.items():
        if region in solution:  # Ensure region has a color in the solution
            color = solution[region]
            draw_node(region, position, color)

    # Draw the edges (connections between regions)
    for region, neighbors_list in neighbors.items():
        start_pos = positions[region]
        for neighbor in neighbors_list:
            if neighbor in positions:  # Ensure neighbor exists in positions
                end_pos = positions[neighbor]
                draw_edge(start_pos, end_pos)

    # Keep the window open until clicked on it
    s.exitonclick()

# generate random places with a defined number of regions and colors associated with them
def generate_large_csp(number_of_regions, number_of_colors):
    # Define the domain of colors
    colors = ['Red', 'Green', 'Blue', 'Black']

    # Define neighbors programmatically (e.g., a grid structure)
    regions = [f"Region_{i}" for i in range(1, number_of_regions + 1)]
    neighbors = {region: [] for region in regions}

    for i in range(number_of_regions):
        key = "Region_" + str(i + 1)
        for j in range(number_of_colors - len(neighbors[key])):
            ran = "Region_" + str(random.randint(1, number_of_regions))
            if len(neighbors[ran]) < number_of_colors and ran not in neighbors[key] and ran != key:
                neighbors[key].append(ran)
                neighbors[ran].append(key)
    return colors, neighbors

# generate board with defined width/height and defined number of max components
# we can only define the ceiling of each while the function picks the actual value for each via a randomization function
def generate_random_board(max_width=15, max_height=15, max_components=5):
    # Randomize board dimensions
    board_width = random.randint(5, max_width)
    board_height = random.randint(5, max_height)

    # Randomize number of components
    num_components = random.randint(5, max_components)

    # Generate random component sizes
    sizes = []
    for _ in range(num_components):
        component_width = random.randint(1, min(board_width, 5))  # Limit individual size to fit board
        component_height = random.randint(1, min(board_height, 5))
        sizes.append((component_width, component_height))

    return board_width, board_height, sizes

random.seed(0) # change seed if you want to see different circuits for the same values

# run tests for regions
number_of_regions = 40  # Large number of regions
number_of_colors = 4  # Number of colors
colors, neighbors = generate_large_csp(number_of_regions, number_of_colors)

# Print an example of the generated CSP
print("Colors:", colors)
print("\nNeighbors:")
print(neighbors)

problem3 = Country_color(colors, neighbors)

start_time2 = time.time()

csp = ConstraintSatisfactionProblem(problem3.domain, problem3.constraint_dict, problem3.condition, True, True, True)
solution_csp = csp.backtracking_search()
problem3.print_solution(solution_csp)

end_time2 = time.time()
print(f"Runtime: {end_time2 - start_time2} seconds")


board_width, board_height, sizes = generate_random_board()

start_time2 = time.time()

print(sizes)
print(board_width, board_height)

# run tests for circuits
problem2 = circuits(board_height, board_width, sizes)
csp = ConstraintSatisfactionProblem(problem2.domain, problem2.constraint_dict, problem2.condition, True, True, True)
solution = csp.backtracking_search()
problem2.print_solution(solution)

end_time2 = time.time()
print(f"Runtime: {end_time2 - start_time2} seconds")

print("\n----------------------------------------\n")

# draw the solution for country colors
# doing it after figuring out the circuit
draw_graph(neighbors, solution_csp)