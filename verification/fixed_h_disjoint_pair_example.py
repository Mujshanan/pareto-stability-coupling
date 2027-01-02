#!/usr/bin/env python3
"""Exact finite replay for one fixed-H six-machine opposing-triple example.

Uses only the Python standard library. It verifies two disjoint triple moves
and enumerates every legal replacement on every four-machine coalition.
"""
from itertools import combinations, product

H = (0, 0, 3, 4, 6, 7)
CONFIG = ((1, 5), (1, 5), (0, 3), (3, 5), (0, 3), (5, 5))
WEIGHTS = (3, 4, 3, 2, 1, 4)
STATES = tuple((r, s) for r in range(6) for s in range(r, 6))


def gain(indices, replacement):
    old = tuple(CONFIG[i] for i in indices)
    g0 = sum(WEIGHTS[i] * (H[replacement[j][0]] - H[old[j][0]])
             for j, i in enumerate(indices))
    g1 = sum(WEIGHTS[i] * (H[replacement[j][1]] - H[old[j][1]])
             for j, i in enumerate(indices))
    return g0, g1


def check_legal(indices, replacement):
    old = tuple(CONFIG[i] for i in indices)
    assert all(0 <= r <= s <= 5 for r, s in replacement)
    assert sum(r for r, _ in old) == sum(r for r, _ in replacement)
    assert sum(s for _, s in old) == sum(s for _, s in replacement)


def check_triple(indices, replacement, expected_gain):
    check_legal(indices, replacement)
    assert gain(indices, replacement) == expected_gain


def enumerate_four_machine_moves():
    rows = []
    total_legal = 0
    total_blocking = 0
    for indices in combinations(range(6), 4):
        old = tuple(CONFIG[i] for i in indices)
        old_r = sum(r for r, _ in old)
        old_s = sum(s for _, s in old)
        legal = 0
        blocking = 0
        for replacement in product(STATES, repeat=4):
            if sum(r for r, _ in replacement) != old_r:
                continue
            if sum(s for _, s in replacement) != old_s:
                continue
            legal += 1
            g0, g1 = gain(indices, replacement)
            if g0 >= 0 and g1 >= 0 and g0 + g1 > 0:
                blocking += 1
        rows.append((indices, legal, blocking))
        total_legal += legal
        total_blocking += blocking
    return rows, total_legal, total_blocking


def main():
    check_triple(
        (0, 1, 3),
        ((0, 5), (5, 5), (0, 5)),
        (20, 0),
    )
    check_triple(
        (2, 4, 5),
        ((0, 4), (0, 2), (5, 5)),
        (0, 5),
    )

    # A four-machine Pareto-positive blocker.
    blocker_indices = (0, 1, 2, 4)
    blocker_replacement = ((0, 4), (0, 4), (1, 4), (1, 4))
    check_legal(blocker_indices, blocker_replacement)
    assert gain(blocker_indices, blocker_replacement) == (0, 1)

    rows, legal, blocking = enumerate_four_machine_moves()
    assert len(rows) == 15
    assert legal == 16651
    assert blocking == 3724

    print("fixed H opposing-triple example: PASS")
    print("A=(0,1,3), gain=(20,0)")
    print("B=(2,4,5), gain=(0,5)")
    print("four-machine blocker=(0,1,2,4), gain=(0,1)")
    print(f"four-machine coalitions={len(rows)}")
    print(f"legal four-machine replacements={legal}")
    print(f"Pareto-positive four-machine replacements={blocking}")
    for indices, nlegal, nblocking in rows:
        print(f"{indices}: legal={nlegal}, blocking={nblocking}")


if __name__ == "__main__":
    main()
