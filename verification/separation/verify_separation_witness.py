#!/usr/bin/env python3
"""Exact Fraction replay for the six-machine parameterized Separation witness.

Model:
  S = {(r,s) in Z^2 : 0 <= r <= s <= 5}
  H_a = (0, a, a+1, a+3, a+6, a+10)
  C = ((0,0),(0,0),(0,0),(1,1),(1,3),(2,5))
  lambda = (7,3,1,9,10,10)

Checks all 15 four-machine coalitions and every feasible resource-preserving
replacement.  All arithmetic, including parameter endpoints, is Fraction.
No third-party packages are required.
"""
from fractions import Fraction as F
from itertools import combinations, product

STATES = tuple((r, s) for r in range(6) for s in range(r, 6))
C = ((0, 0), (0, 0), (0, 0), (1, 1), (1, 3), (2, 5))
LAM = tuple(map(F, (7, 3, 1, 9, 10, 10)))
OFFSETS = (0, 0, 1, 3, 6, 10)
A_LO = F(50, 19)
A_HI = F(20, 7)


def h_affine(k):
    """Return (slope, intercept) for H_a(k) = slope*a + intercept."""
    return (F(0), F(0)) if k == 0 else (F(1), F(OFFSETS[k]))


def h_difference_affine(new_k, old_k):
    x = h_affine(new_k)
    y = h_affine(old_k)
    return x[0] - y[0], x[1] - y[1]


def gain_affine(coalition, replacement, coordinate):
    """Affine weighted gain p*a+q in one coordinate."""
    p = q = F(0)
    for i, new_state in zip(coalition, replacement):
        dp, dq = h_difference_affine(new_state[coordinate], C[i][coordinate])
        p += LAM[i] * dp
        q += LAM[i] * dq
    return p, q


def affine_value(g, a):
    return g[0] * a + g[1]


def is_pareto_block(g0, g1, a):
    x, y = affine_value(g0, a), affine_value(g1, a)
    return x >= 0 and y >= 0 and x + y > 0


def enumerate_moves():
    moves = []
    counts = {}
    for coalition in combinations(range(6), 4):
        old = tuple(C[i] for i in coalition)
        total_r = sum(x[0] for x in old)
        total_s = sum(x[1] for x in old)
        count = 0
        for replacement in product(STATES, repeat=4):
            if replacement == old:
                continue
            if (sum(x[0] for x in replacement) != total_r or
                    sum(x[1] for x in replacement) != total_s):
                continue
            count += 1
            g0 = gain_affine(coalition, replacement, 0)
            g1 = gain_affine(coalition, replacement, 1)
            moves.append((coalition, replacement, g0, g1))
        counts[coalition] = count
    return moves, counts


def all_breakpoints(moves):
    roots = {F(1)}
    for _, _, g0, g1 in moves:
        for g in (g0, g1, (g0[0] + g1[0], g0[1] + g1[1])):
            if g[0]:
                root = -g[1] / g[0]
                if root >= 1:
                    roots.add(root)
    return sorted(roots)


def stable_components(moves):
    roots = all_breakpoints(moves)
    open_cells = []
    for left, right in zip(roots, roots[1:]):
        sample = (left + right) / 2
        blocked = any(is_pareto_block(g0, g1, sample)
                      for _, _, g0, g1 in moves)
        if not blocked:
            open_cells.append((left, right))
    # The final unbounded cell.
    tail_sample = roots[-1] + 1
    tail_stable = not any(is_pareto_block(g0, g1, tail_sample)
                          for _, _, g0, g1 in moves)
    if tail_stable:
        open_cells.append((roots[-1], None))
    stable_points = tuple(
        x for x in roots
        if not any(is_pareto_block(g0, g1, x) for _, _, g0, g1 in moves)
    )
    return tuple(open_cells), stable_points, len(roots)


def find_endpoint_blocker(moves, a):
    for coalition, replacement, g0, g1 in moves:
        if is_pareto_block(g0, g1, a):
            return coalition, replacement, affine_value(g0, a), affine_value(g1, a)
    return None


def main():
    moves, counts = enumerate_moves()
    assert len(counts) == 15
    assert len(moves) == 9613
    assert sum(counts.values()) == 9613

    components, stable_points, n_breakpoints = stable_components(moves)
    assert components == ((A_LO, F(8, 3)), (F(8, 3), F(25, 9)),
                          (F(25, 9), A_HI))
    assert stable_points == (F(8, 3), F(25, 9))

    # The union of these adjacent open cells and stable breakpoints is
    # exactly (50/19, 20/7).
    assert A_LO not in stable_points and A_HI not in stable_points

    # Opposing disjoint triple moves.
    # A on machines (0,1,5), first coordinate:
    # [(0,0),(0,0),(2,5)] -> [(1,1),(0,0),(1,4)]
    move_a_gain = 7 * F(1)  # symbolic slope coefficient
    gain_a = (F(7), F(-10))  # 7a - 10

    # B on machines (2,3,4), second coordinate:
    # [(0,0),(1,1),(1,3)] -> [(0,0),(0,0),(2,4)]
    gain_b = (F(-9), F(30))  # 30 - 9a

    for a in (F(8, 3), F(53, 20)):
        assert affine_value(gain_a, a) > 0
        assert affine_value(gain_b, a) > 0
        assert not any(is_pareto_block(g0, g1, a)
                       for _, _, g0, g1 in moves)

    # Exact boundary blockers: lower endpoint has (0, positive);
    # upper endpoint has (positive, 0).
    low = find_endpoint_blocker(moves, A_LO)
    high = find_endpoint_blocker(moves, A_HI)
    assert low is not None and low[2] == 0 and low[3] > 0
    assert high is not None and high[2] > 0 and high[3] == 0

    # At a=8/3 and a=53/20, count zero-zero moves and certify a
    # per-move strict-negative margin: max(-G0,-G1) >= margin.
    margin_data = {}
    for a in (F(8, 3), F(53, 20)):
        zero_zero = 0
        margins = []
        for _, _, g0, g1 in moves:
            x, y = affine_value(g0, a), affine_value(g1, a)
            if x == 0 and y == 0:
                zero_zero += 1
            else:
                margins.append(max(-x, -y))
        margin_data[a] = (zero_zero, min(margins))
    assert margin_data[F(8, 3)] == (18, F(2, 3))
    assert margin_data[F(53, 20)] == (18, F(7, 20))

    print("PASS: exact Fraction enumeration")
    print(f"four-machine coalitions: {len(counts)}")
    print(f"feasible nonidentity replacements: {len(moves)}")
    print(f"parameter breakpoints partitioned: {n_breakpoints}")
    print(f"exact 4-stability interval: ({A_LO}, {A_HI})")
    print(f"lower endpoint blocker: {low}")
    print(f"upper endpoint blocker: {high}")
    print(f"at a=8/3: opposing gains = "
          f"({affine_value(gain_a, F(8,3))}, "
          f"{affine_value(gain_b, F(8,3))}); "
          f"zero-zero={margin_data[F(8,3)][0]}, "
          f"margin={margin_data[F(8,3)][1]}")
    print(f"at a=53/20: opposing gains = "
          f"({affine_value(gain_a, F(53,20))}, "
          f"{affine_value(gain_b, F(53,20))}); "
          f"zero-zero={margin_data[F(53,20)][0]}, "
          f"margin={margin_data[F(53,20)][1]}")
    print("CONCLUSION: a=53/20 < 8/3 is an exact 4-stable opposing-pair "
          "counterexample to the proposed subcritical exclusion.")


if __name__ == "__main__":
    main()