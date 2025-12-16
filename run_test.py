from Country_color import Country_color
from circuits import circuits
from constraintS import ConstraintSatisfactionProblem
import time
import random




# Define possible colors for each region
colors = ['Red', 'Green', 'Blue']

# Define neighboring regions (constraints)
neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V': ['SA', 'NSW'],
    'T': []  # Tasmania has no neighboring regions on this map
}
start_time = time.time()

problem1 = Country_color(colors, neighbors)
csp = ConstraintSatisfactionProblem(problem1.domain, problem1.constraint_dict, problem1.condition, True, True, True)
solution = csp.backtracking_search()
problem1.print_solution(solution)

end_time = time.time()
print(f"Runtime: {end_time - start_time} seconds")

print("\n----------------------------------------\n")

# Example setup for the board and pieces
board_width = 5
board_height = 5

sizes = [(3,1), (3,1), (2,2), (5,1), (5,2)]

start_time2 = time.time()

problem2 = circuits(board_height, board_width, sizes)
csp = ConstraintSatisfactionProblem(problem2.domain, problem2.constraint_dict, problem2.condition, True, True, True)
solution = csp.backtracking_search()
problem2.print_solution(solution)

end_time2 = time.time()
print(f"Runtime: {end_time - start_time} seconds")

print("\n----------------------------------------\n")





