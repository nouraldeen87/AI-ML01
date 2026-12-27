#!/usr/bin/env python3
"""Exercise 00: solve a 3x3 sliding puzzle with BFS.

Usage:
    python3 puzzle_solver.py                      random initial state
    python3 puzzle_solver.py 1 2 3 4 0 6 7 5 8    forced initial state (0 = empty)
"""
import random
import sys
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def read_state(args):
    """Return the initial state from the arguments, or a random one."""
    if not args:
        tiles = list(GOAL)
        random.shuffle(tiles)
        return tuple(tiles)
    # accepts both: 1 2 3 ... and "1 2 3 ..."
    values = " ".join(args).split()
    try:
        state = tuple(int(v) for v in values)
    except ValueError:
        sys.exit("Error: all values must be integers.")
    if sorted(state) != list(range(9)):
        sys.exit("Error: give each number from 0 to 8 exactly once.")
    return state


def print_state(state):
    for row in range(0, 9, 3):
        print(*state[row:row + 3])


def is_solvable(state):
    """On a 3x3 board, a state is solvable if the inversion count is even."""
    tiles = [t for t in state if t != 0]
    inversions = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1
    return inversions % 2 == 0


def neighbors(state):
    """Yield every state reachable with one move."""
    empty = state.index(0)
    row, col = divmod(empty, 3)
    for d_row, d_col in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        new_row, new_col = row + d_row, col + d_col
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            target = new_row * 3 + new_col
            new_state = list(state)
            new_state[empty], new_state[target] = new_state[target], 0
            yield tuple(new_state)


def solve(start):
    """Breadth-first search. Return the list of states after each move."""
    parents = {start: None}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if state == GOAL:
            path = []
            while parents[state] is not None:
                path.append(state)
                state = parents[state]
            return path[::-1]
        for nxt in neighbors(state):
            if nxt not in parents:
                parents[nxt] = state
                queue.append(nxt)
    return None


def main():
    start = read_state(sys.argv[1:])
    print("Initial state of the puzzle:")
    print_state(start)
    print("Solving the puzzle...")
    if not is_solvable(start):
        print("Puzzle is unsolvable!")
        return
    path = solve(start)
    print(f"Solution found in {len(path)} steps.")
    for number, state in enumerate(path, 1):
        print(f"Step {number}:")
        print_state(state)


if __name__ == "__main__":
    main()
