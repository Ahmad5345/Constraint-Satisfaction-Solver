from collections import defaultdict, deque
import copy

# Define the class for a Constraint Satisfaction Problem (CSP)
class ConstraintSatisfactionProblem:
    def __init__(self, domains, constraint_dict, condition, use_heristics=True, use_lcv=True, use_arc=True):
        self.condition = condition  # Condition for constraints
        self.variables = list(domains.keys())
        self.domains = domains
        self.constraints = self.add_constraint(constraint_dict)  # Constraints between variable pairs
        self.use_heuristics = use_heristics  # Use MRV and Degree heuristics
        self.use_lcv = use_lcv  # Use Least Constraining Value heuristic
        self.use_arc = use_arc  # Use Arc Consistency (AC-3) for inference

    def add_constraint(self, neighbors):

        constraints = defaultdict(lambda: defaultdict(list))
        # Add constraints so that neighboring regions have different colors
        for region, neighbors_list in neighbors.items():
            for neighbor in neighbors_list:
                # Ensure no two neighboring regions can have the same color
                c = []
                for c1 in self.domains[region]:
                    for c2 in self.domains[neighbor]:
                        if self.condition(c1,c2):
                            c.append((c1,c2))
                self.add_constraint_helper(constraints, region, neighbor, c)
        return constraints

    def add_constraint_helper(self, constraints, var1, var2, allowed_pairs):
        #Adds a binary constraint between two variables with a list of allowed value pairs.
        constraints[var1][var2] = allowed_pairs
        constraints[var2][var1] = []  # Initialize the list for reversed pairs
        for a, b in allowed_pairs:  # Iterate through the pairs
            constraints[var2][var1].append((b, a))  # Add the reversed pair

    def is_consistent(self, var, value, assignment):
        #Checks if assigning a value to var is consistent with the current assignment.
        for other_var, other_value in assignment.items():
            if other_var in self.constraints[var]:
                if (value, other_value) not in self.constraints[var][other_var]:
                    return False
        return True

    def select_unassigned_variable(self, assignment):
        # Without heuristics, return the first unassigned variable
        unassigned_vars = []
        for v in self.variables:
            if v not in assignment:
                unassigned_vars.append(v)

        if not unassigned_vars:
            return None

        if not self.use_heuristics:
            return unassigned_vars[0] if unassigned_vars else None
        else:
            min_value = unassigned_vars
            # MRV
            min_len = float('inf')
            min_value = []
            for var in unassigned_vars:
                if len(self.domains[var]) < min_len:
                    min_value = []
                    min_len = len(self.domains[var])
                if min_len == len(self.domains[var]):
                    min_value.append(var) # give me a list of all vars which are minimum
            # degree heuristic
            max_degree = -1
            max_degree_value = min_value[0]
            for i in min_value:
                count = 0
                for var2 in unassigned_vars:
                    if var2 in self.constraints[i]:
                        count = count + 1
                if count > max_degree:
                    max_degree = count
                    max_degree_value = i

                return max_degree_value

    def order_domain_values(self, var, assignment):
        if not self.use_lcv:
            # Without heuristics, return the domain as is
            return self.domains[var]
        else:
            # Using least Constraining Value (LCV) heuristic
            return sorted(self.domains[var], key=lambda val: self.count_conflicts(var, val, assignment))

    def count_conflicts(self, var, value, assignment):
        """Counts conflicts for Least Constraining Value (LCV) heuristic."""
        conflicts = 0
        for neighbor in self.constraints[var]:
            if neighbor not in assignment:
                # Iterate over each possible value in the domain of the neighbor
                for val in self.domains[neighbor]:

                    # Check if the current value (value) of var conflicts with val of the neighbor
                    if (value, val) not in self.constraints[var][neighbor]:
                        # If there's a conflict, increment the conflict count
                        conflicts += 1
        return conflicts

    def inference(self, assignment, var, value):
        #Performs inference (e.g., AC-3) after assigning a variable to see if we can shorten our domains
        def ac3():
            if not self.use_arc:
                return True
            queue = deque()
            for v in self.constraints[var]:
                queue.append((v, var))
            while queue:
                (xi, xj) = queue.popleft()
                if revise(xi, xj):
                    if not self.domains[xi]:
                        return False  # Domain wiped out
                    for xk in self.constraints[xi]:
                        if xk != xj:
                            queue.append((xk, xi))
            return True

        def revise(xi, xj):
            """Revise the domain of xi to satisfy constraints with xj."""
            revised = False
            # Create a copy of the domain of xi to iterate over

            satisfies_constraint = False
            to_remove = []
            for x in self.domains[xi]:  # Iterate through each value in xi's domain
                    satisfies_constraint = False
                    for y in self.domains[xj]:
                        if (x, y) in self.constraints[xi][xj]:
                            satisfies_constraint = True
                            break
                    if not satisfies_constraint:
                        to_remove.append(x) # make a list of things that I would want to remove from domains

            for x in to_remove:
                self.domains[xi].remove(x)
                revised = True
            return revised
        return ac3()

    def backtracking_search(self):
        # Performs backtracking search with optional inference

        def backtrack(assignment):
            if len(assignment) == len(self.variables):
                return assignment  # Found a solution
            var = self.select_unassigned_variable(assignment)

            for value in self.order_domain_values(var, assignment):
                if self.is_consistent(var, value, assignment):
                    assignment[var] = value
                    original_domains = copy.deepcopy(self.domains) # make a copy for later restoration
                    if self.inference(assignment, var, value):
                        result = backtrack(assignment) # recurse
                        if result:
                            return result
                        self.domains = original_domains  # Restore domains
                    del assignment[var]
            return None
        result = backtrack({})
        return result