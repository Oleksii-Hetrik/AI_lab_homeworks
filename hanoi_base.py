import math
from search import Problem


class Hanoi(Problem):
    def __init__(self):
        # super().__init__(write initial state here, [write goal states here])
        super().__init__([{1, 2, 3}, set(), set()], [set(), set(), {1, 2, 3}])

    def actions(self, state):
        acts = []
        inf_set = {math.inf}
        for i in range(3):
            for j in range(3):
                if i != j:
                    for k in range(1, 4):
                        # Check if disk k is the smallest on peg i and can be moved to peg j
                        if k == min(state[i].union(inf_set)) and k < min(state[j].union(inf_set)):
                            acts.append("o {} {} {}".format(i + 1, j + 1, k))
        return acts

    def result(self, state, action):
        i, j, k = action.split(' ')[1:]
        i, j, k = int(i), int(j), int(k)

        new_state = state.copy()
        for l in range(1, 4):
            if l == j:
                new_state[l - 1] = state[l - 1].union({k})
            else:
                new_state[l - 1] = state[l - 1].difference({k})
        return new_state


def main():
    h = Hanoi()

    # Test if actions works correctly
    print(h.actions([{1, 2, 3}, set(), set()]))
    print(h.result(
        state=[{1, 2, 3}, set(), set()],
        action="o 1 3 1"
    ))
    print(h.actions([{2, 3}, set(), {1}]))
    print(h.result(
        state=[{2, 3}, set(), {1}],
        action="o 1 2 2"
    ))
    print(h.actions([{3}, {2}, {1}]))
    print(h.result(
        state=[{3}, {2}, {1}],
        action="o 3 2 1"
    ))
    print(h.actions([{3}, {1, 2}, set()]))
    print(h.result(
        state=[{3}, {1, 2}, set()],
        action="o 1 3 3"
    ))
    print(h.actions([set(), {1, 2}, {3}]))
    print(h.result(
        state=[set(), {1, 2}, {3}],
        action="o 2 1 1"
    ))
    print(h.actions([{1}, {2}, {3}]))
    print(h.result(
        state=[{1}, {2}, {3}],
        action="o 2 3 2"
    ))
    print(h.actions([{1}, set(), {2, 3}]))
    print(h.result(
        state=[{1}, set(), {2, 3}],
        action="o 1 3 1"
    ))
    print("longer solution: ")
    print(h.result(
        state=[{1, 2, 3}, set(), set()],
        action="o 1 2 1"
    ))
    print(h.result(
        state=[{2, 3}, {1}, set()],
        action="o 1 3 2"
    ))
    print(h.result(
        state=[{3}, {1}, {2}],
        action="o 2 3 1"
    ))
    print(h.result(
        state=[{3}, set(), {1, 2}],
        action="o 1 2 3"
    ))
    print(h.result(
        state=[set(), {3}, {1, 2}],
        action="o 3 1 1"
    ))
    print(h.result(
        state=[{1}, {3}, {2}],
        action="o 3 2 2"
    ))
    print(h.result(
        state=[{1}, {2, 3}, set()],
        action="o 1 3 1"
    ))
    print(h.result(
        state=[set(), {2, 3}, {1}],
        action="o 2 1 2"
    ))
    print(h.result(
        state=[{2}, {3}, {1}],
        action="o 3 1 1"
    ))
    print(h.result(
        state=[{1, 2}, {3}, set()],
        action="o 2 3 3"
    ))
    print(h.result(
        state=[{1, 2}, set(), {3}],
        action="o 1 2 1"
    ))
    print(h.result(
        state=[{2}, {1}, {3}],
        action="o 1 3 2"
    ))
    print(h.result(
        state=[set(), {1}, {2, 3}],
        action="o 2 3 1"
    ))

main()
