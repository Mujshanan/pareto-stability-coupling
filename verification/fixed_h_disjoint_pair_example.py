#!/usr/bin/env python3
"""Exact finite replay for one fixed-H six-machine opposing-triple example.

Uses only the Python standard library. It enumerates all legal triple moves,
all complementary opposing-triple candidates, and all four-machine moves.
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


def enumerate_triple_moves(indices):
    old = tuple(CONFIG[i] for i in indices)
    old_r = sum(r for r, _ in old)
    old_s = sum(s for _, s in old)
    moves = []
    for replacement in product(STATES, repeat=3):
        if sum(r for r, _ in replacement) != old_r:
            continue
        if sum(s for _, s in replacement) != old_s:
            continue
        moves.append((*gain(indices, replacement), replacement))
    return moves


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
    # Exact examples with disjoint supports.
    A = (0, 1, 3)
    move_A = ((0, 5), (5, 5), (0, 5))
    assert gain(A, move_A) == (20, 0)
    check_legal(A, move_A)

    B = (2, 4, 5)
    move_B = ((0, 4), (0, 2), (5, 5))
    assert gain(B, move_B) == (0, 5)
    check_legal(B, move_B)

    # Enumerate every legal triple move for each of the 20 triples.
    triple_rows = {}
    total_triple_moves = 0
    for indices in combinations(range(6), 3):
        moves = enumerate_triple_moves(indices)
        positive0 = [m for m in moves if m[0] > 0]
        positive1 = [m for m in moves if m[1] > 0]
        max0 = max(m[0] for m in moves)
        max1 = max(m[1] for m in moves)
        triple_rows[indices] = (len(moves), len(positive0), len(positive1),
                                max0, max1)
        total_triple_moves += len(moves)

    # Test both orientations of every unordered complementary partition.
    candidates = []
    for A0 in combinations(range(6), 3):
        B0 = tuple(i for i in range(6) if i not in A0)
        if A0 > B0:
            continue
        for A, B in ((A0, B0), (B0, A0)):
            arow = triple_rows[A]
            brow = triple_rows[B]
            if arow[1] and brow[2]:
                candidates.append((A, B, arow[1], brow[2], arow[3], brow[4]))

    expected = [
        ((0, 1, 3), (2, 4, 5), 20, 55, 20, 5),
        ((0, 1, 4), (2, 3, 5), 18, 75, 12, 4),
        ((0, 1, 5), (2, 3, 4), 22, 73, 12, 6),
        ((1, 4, 5), (0, 2, 3), 16, 59, 8, 4),
        ((1, 3, 5), (0, 2, 4), 19, 12, 16, 5),
        ((1, 3, 4), (0, 2, 5), 46, 63, 16, 3),
        ((0, 3, 4), (1, 2, 5), 46, 63, 10, 2),
        ((0, 3, 5), (1, 2, 4), 14, 12, 10, 5),
        ((0, 4, 5), (1, 2, 3), 10, 59, 5, 4),
    ]
    assert total_triple_moves == 1667
    assert candidates == expected

    # A four-machine Pareto-positive blocker.
    blocker_indices = (0, 1, 2, 4)
    blocker_replacement = ((0, 4), (0, 4), (1, 4), (1, 4))
    check_legal(blocker_indices, blocker_replacement)
    assert gain(blocker_indices, blocker_replacement) == (0, 1)

    rows, legal, blocking = enumerate_four_machine_moves()
    assert len(rows) == 15
    assert legal == 16651
    assert blocking == 3724

    print("fixed H triple and four-machine replay: PASS")
    print(f"legal triple replacement tuples={total_triple_moves}")
    print("complementary opposing candidates:")
    for row in candidates:
        print(row)
    print("four-machine blocker=(0,1,2,4), gain=(0,1)")
    print(f"four-machine coalitions={len(rows)}")
    print(f"legal four-machine replacements={legal}")
    print(f"Pareto-positive four-machine replacements={blocking}")
    for indices, nlegal, nblocking in rows:
        print(f"{indices}: legal={nlegal}, blocking={nblocking}")


if __name__ == "__main__":
    main()
