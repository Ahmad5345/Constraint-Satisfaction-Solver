from constraintS import ConstraintSatisfactionProblem

class circuits:

    def __init__(self, board_height, board_width, sizes):
        self.board_width = board_width
        self.board_height = board_height
        self.domain = self.domain_maker(sizes)
        self.constraint_dict = self.constraint(len(sizes))


    # make a domain for each circuit
    def domain_maker(self, sizes):
        d = {}
        v = len(sizes)
        for i in range(v):
            array = []
            for x in range(self.board_width):
                for y in range(self.board_height):
                    # if the piece fits in this position, add to domain
                    if (x+sizes[i][0] - 1) < self.board_width and (y+sizes[i][1] - 1) < self.board_height:
                        array.append((x, y, x+sizes[i][0] - 1, y+sizes[i][1] - 1))
            d[i] = array
        return d

    # Ensure pieces do not overlap
    def condition(self, piece1, piece2):
        if piece1 == piece2:
            return False
        else:
            return piece1[2] < piece2[0] or piece1[3] < piece2[1] or piece1[0] > piece2[2] or piece1[1] > piece2[3]

    # make a constraint dict with every piece that lists all the possible position were 2 pieces can be placed on a board
    # domain makes sure pieces never go out of the board
    # condition makes sure that pieces never overlap
    def constraint(self, variables):
        d = {}
        for i in range(variables):
            d[i] = [v for v in range(variables) if v != i]
        return d

    # Display the solution in a pretty way
    def print_solution(self, solution):
        if solution:
            print("Solution found:")
            for piece_id, position in solution.items():
                print(f"Piece {piece_id} placed at {position}")

            print("\nGrid representation:")
            grid = []
            for i in range(self.board_height):
                row = []
                for J in range(self.board_width):
                    row.append('.')
                grid.append(row)
            # Place each piece on the grid
            for piece_num, (left, bottom, width, length) in solution.items():
                for y in range(bottom, length + 1):
                    for x in range(left, width + 1):
                        invert_y = self.board_height - y - 1
                        grid[invert_y][x] = chr(65 + piece_num)
            # Print out the grid
            for row in grid:
                print(" ".join(row))
        else:
            print("No solution found.")


