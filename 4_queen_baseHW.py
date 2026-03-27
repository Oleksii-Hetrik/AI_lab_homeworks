from search import Problem, Trial_Error, Node

from collections import deque


def convert_state_to_list(state_touple):
    return [list(x) for x in state_touple]


def convert_state_to_tuple(state_list):
    return tuple([tuple(x) for x in state_list])


def pritn_state(state):
    for x in state:
        print(x)


# --- Problem Logic from Images 1 & 2 ---
class FourQueensProblem(Problem):
    def __init__(self):
        super().__init__(((0, 0, 0, 0),
                          (0, 0, 0, 0),
                          (0, 0, 0, 0),
                          (0, 0, 0, 0)))

    def actions(self, state):
        acts = []
        for i in range(4):
            for j in range(4):
                if state[i][j] == 0:
                    acts.append("o {} {}".format(i + 1, j + 1))
        return acts

    def result(self, state, action):
        # i is row, j is column (1-indexed in action string)
        i, j = int(action.split(" ")[1]) - 1, int(action.split(" ")[2]) - 1
        new_state = convert_state_to_list(state)
        for l in range(4):
            for k in range(4):
                if l == i and k == j:
                    new_state[l][k] = 1  # Place Queen
                elif l == i or k == j or abs(i - l) == abs(j - k):
                    new_state[l][k] = 2  # Mark as blocked
        return convert_state_to_tuple(new_state)

    def goal_test(self, state):
        # Checks if every row has exactly one queen (1)
        return all([any(row[j] == 1 for j in range(4)) for row in state])


# --- Search Algorithms from Images 2, 3, & 4 ---
def breadth_first_search(problem):
    frontier = deque([Node(problem.initial)])
    while frontier:
        node = frontier.popleft()
        if problem.goal_test(node.state):
            return node
        frontier.extend(node.expand(problem))
    return None


def depth_first_search(problem):
    frontier = ([Node(problem.initial)])
    while frontier:
        node = frontier.pop()
        if problem.goal_test(node.state):
            return node
        frontier.extend(node.expand(problem))
    return None


def breadth_first_graph_search(problem):
    frontier = deque([Node(problem.initial)])
    expored = set()  # Kept typo from image
    while frontier:
        node = frontier.popleft()
        expored.add(node.state)
        for child in node.expand(problem):
            if child.state not in expored and child not in frontier:
                if problem.goal_test(child.state):
                    return child
                frontier.append(child)
    return None


def deapth_first_graph_search(problem):  # Kept typo from image
    frontier = ([Node(problem.initial)])
    expored = set()
    while frontier:
        node = frontier.pop()
        expored.add(node.state)
        for child in node.expand(problem):
            if child.state not in expored and child not in frontier:
                if problem.goal_test(child.state):
                    return child
                frontier.append(child)
    return None


def main():
    problem = FourQueensProblem()
    algorithms = [
        ("Breadth-First Search (Tree)", breadth_first_search),
        ("Depth-First Search (Tree)", depth_first_search),
        ("Breadth-First Graph Search", breadth_first_graph_search),
        ("Depth-First Graph Search", deapth_first_graph_search)
    ]

    print("--- 4-Queens Search Variations ---")
    for name, alg in algorithms:
        print(f"\nTesting Algorithm: {name}")
        solution_node = alg(problem)

        if solution_node:
            print(f"Path to Solution (Actions): {solution_node.path()}")
            print("Final State Board:")
            pritn_state(solution_node.state)
        else:
            print("No solution found.")


if __name__ == "__main__":
    main()