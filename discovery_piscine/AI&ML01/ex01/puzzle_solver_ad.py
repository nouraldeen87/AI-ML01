#!/usr/bin/env python3
"""Exercise 01: find the shortest solution of a 3x3 sliding puzzle.

Depth-first search with pruning (branch and bound).

Usage:
    python3 puzzle_solver_ad.py                      random initial state
    python3 puzzle_solver_ad.py 1 2 3 4 0 6 7 5 8    forced initial state (0 = empty)
"""
import random
import sys

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MAX_MOVES = 31  # no solvable 3x3 puzzle needs more moves than this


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


def distance(state):
    """Manhattan distance: a lower bound on the number of moves still needed."""
    total = 0
    for index, tile in enumerate(state):
        if tile != 0:
            row, col = divmod(index, 3)
            goal_row, goal_col = divmod(tile - 1, 3)
            total += abs(row - goal_row) + abs(col - goal_col)
    return total


def solve(start):
    """Explore the paths depth first and keep the shortest one."""
    best_path = None
    best_length = MAX_MOVES + 1
    reached = {}  # state -> fewest moves used to reach it
    path = []

    def search(state):
        nonlocal best_path, best_length
        moves = len(path)
        # Cut the branch if it cannot beat the best solution found
        if moves + distance(state) >= best_length:
            return
        # or if this state was already reached with as few moves
        if moves >= reached.get(state, best_length):
            return
        reached[state] = moves

        if state == GOAL:
            best_path, best_length = path.copy(), moves
            print(f"Solving in {moves} moves")
            return

        for nxt in neighbors(state):
            path.append(nxt)
            search(nxt)
            path.pop()

    search(start)
    return best_path


def main():
    start = read_state(sys.argv[1:])
    print("Initial state of the puzzle:")
    print_state(start)
    print("Solving the puzzle...")
    if not is_solvable(start):
        print("Puzzle is unsolvable!")
        return
    path = solve(start)
    print(f"Shortest path found: {len(path)} moves")
    for number, state in enumerate(path, 1):
        print(f"Step {number}:")
        print_state(state)


if __name__ == "__main__":
    main()
