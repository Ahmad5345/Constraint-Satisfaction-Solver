class Country_color:

    def __init__(self, colors, neighbors):
        self.domain = self.domain_maker(colors, list(neighbors.keys()))
        self.constraint_dict = neighbors

    # 2 places with the same color cannot be together
    def condition(self, c1, c2):
        return c1 != c2

    # initialize the domain of all places with colors
    def domain_maker(self, colors, variables):
        d = {}
        for variable in variables:
            d[variable] = colors
        return d

    # print what we found after running the algorithm
    def print_solution(self, solution):
        print("Solution:", solution)

