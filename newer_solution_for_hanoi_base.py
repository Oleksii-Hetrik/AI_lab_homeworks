
from collections import deque
from search import Problem, Node


class Hanoi(Problem):
    def __init__(self):
        # State must be immutable to be stored in the 'explored' set.
        # We use a tuple of frozensets: (Peg 1, Peg 2, Peg 3)
        initial_state = (frozenset({1, 2, 3}), frozenset(), frozenset())
        goal_state = (frozenset(), frozenset(), frozenset({1, 2, 3}))
        super().__init__(initial_state, goal_state)

    def actions(self, state):
        acts = []
        for i in range(3):  # Source peg
            if not state[i]:  # If the peg is empty, skip it
                continue

            disk = min(state[i])  # The top disk is the smallest one on the peg

            for j in range(3):  # Destination peg
                if i != j:
                    # Can move if destination is empty OR destination's top disk is larger
                    if not state[j] or disk < min(state[j]):
                        acts.append(f"o {i + 1} {j + 1} {disk}")
        return acts

    def result(self, state, action):
        parts = action.split(' ')
        source = int(parts[1]) - 1
        dest = int(parts[2]) - 1
        disk = int(parts[3])

        # Convert tuple of frozensets to list of standard sets to modify them
        new_state = [set(peg) for peg in state]

        # Execute the move
        new_state[source].remove(disk)
        new_state[dest].add(disk)

        # Convert back to an immutable tuple of frozensets
        return tuple(frozenset(peg) for peg in new_state)

    def goal_test(self, state):
        return state == self.goal


# --- Added Missing Function ---
def print_state(state):
    for i, peg in enumerate(state):
        # Sort the disks to display them nicely from smallest to largest
        disks = sorted(list(peg))
        print(f"  Peg {i + 1}: {disks}")
    print()


def breadth_first_graph_search(problem):
    frontier = deque([Node(problem.initial)])
    explored = set()

    while frontier:
        node = frontier.popleft()

        if problem.goal_test(node.state):
            return node

        explored.add(node.state)

        for child in node.expand(problem):
            # Check if state is unexplored to avoid infinite loops
            if child.state not in explored and child not in frontier:
                frontier.append(child)

    return None


def depth_first_graph_search(problem):
    frontier = [Node(problem.initial)]
    explored = set()

    while frontier:
        node = frontier.pop()

        if problem.goal_test(node.state):
            return node

        explored.add(node.state)

        for child in node.expand(problem):
            if child.state not in explored and child not in frontier:
                frontier.append(child)

    return None


def main():
    hanoi_problem = Hanoi()
    print("Initial State:")
    print_state(hanoi_problem.initial)
    print("------------------------")

    print("\nSolving with BFS...")
    bfs_solution_node = breadth_first_graph_search(hanoi_problem)

    if bfs_solution_node:
        print("BFS Solution Found! Final State:")
        print_state(bfs_solution_node.state)
    else:
        print("No BFS solution found.")

    print("-" * 20)

    print("\nSolving with DFS...")
    dfs_solution_node = depth_first_graph_search(hanoi_problem)

    if dfs_solution_node:
        print("DFS Solution Found! Final State:")
        print_state(dfs_solution_node.state)
    else:
        print("No DFS solution found.")


if __name__ == "__main__":
    main()