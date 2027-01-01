#!/usr/bin/env python3
"""Independent exact verifier for reported kink-1 opposing-triple witnesses.

Usage:
    python verify_kink1_4stability.py kink1_46_pairs_exact_audit.json

Checks only records marked COUNTEREXAMPLE. It independently:
  * checks exact positive rational weights and opposing weighted gains;
  * reconstructs disjoint feasible triple moves realizing the recorded
    coordinate-gain vectors, conserving both resources;
  * exhausts every resource-preserving replacement for every coalition of
    size 1, 2, 3, and 4, checking the exact Pareto-positive cone.

It does not certify the PR's separate 22 INFEASIBLE_4STABLE records.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

H = (0, 3, 4, 6, 9, 13)
STATES = tuple((r, s) for r in range(6) for s in range(r, 6))


def replacement_tables():
    tables = {}
    for k in range(1, 5):
        by_resource = defaultdict(list)
        for repl in product(STATES, repeat=k):
            key = (sum(x[0] for x in repl), sum(x[1] for x in repl))
            by_resource[key].append(repl)
        tables[k] = by_resource
    return tables


def exact_dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def find_coordinate_move_on_coalition(ms, coalition, target, coordinate, by_resource):
    old = tuple(ms[i] for i in coalition)
    key = (sum(x[0] for x in old), sum(x[1] for x in old))
    for repl in by_resource[key]:
        gain = [0] * 6
        for p, i in enumerate(coalition):
            gain[i] = H[repl[p][coordinate]] - H[old[p][coordinate]]
        if gain == target:
            return repl
    return None


def verify_opposing_pair(ms, al, be, lam, triple_table):
    if len(ms) != 6 or any(x not in STATES for x in ms):
        raise ValueError("configuration contains an invalid state")
    if len(al) != 6 or len(be) != 6:
        raise ValueError("gain vectors must have length six")
    if any(not isinstance(x, int) or isinstance(x, bool) for x in al + be):
        raise ValueError("gain vectors must contain integers")
    if len(lam) != 6 or any(x <= 0 for x in lam):
        raise ValueError("weights must be six positive rationals")
    g0, g1 = exact_dot(lam, al), exact_dot(lam, be)
    if not (g0 > 0 and g1 > 0):
        raise ValueError(f"opposing gains are not both strictly positive: {g0}, {g1}")
    for A in combinations(range(6), 3):
        B = tuple(i for i in range(6) if i not in A)
        Anew = find_coordinate_move_on_coalition(ms, A, al, 0, triple_table)
        if Anew is None:
            continue
        Bnew = find_coordinate_move_on_coalition(ms, B, be, 1, triple_table)
        if Bnew is not None:
            return {"A": A, "A_after": Anew, "B": B, "B_after": Bnew,
                    "gain0": g0, "gain1": g1}
    raise ValueError("could not reconstruct disjoint feasible complementary triple moves")


def verify_four_stability(ms, lam, tables):
    checked = 0
    for k in range(1, 5):
        for coalition in combinations(range(6), k):
            old = tuple(ms[i] for i in coalition)
            key = (sum(x[0] for x in old), sum(x[1] for x in old))
            for repl in tables[k][key]:
                checked += 1
                g0 = sum((lam[i] * (H[repl[p][0]] - H[old[p][0]])
                          for p, i in enumerate(coalition)), Fraction(0))
                g1 = sum((lam[i] * (H[repl[p][1]] - H[old[p][1]])
                          for p, i in enumerate(coalition)), Fraction(0))
                if g0 >= 0 and g1 >= 0 and (g0 > 0 or g1 > 0):
                    return False, checked, {
                        "coalition": coalition, "replacement": repl,
                        "gain0": g0, "gain1": g1,
                    }
    return True, checked, None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()
    bundle = json.loads(args.audit.read_text(encoding="utf-8"))
    if tuple(bundle.get("H", ())) != H:
        raise ValueError(f"unexpected payoff profile: {bundle.get('H')!r}")
    records = [r for r in bundle.get("records", []) if r.get("status") == "COUNTEREXAMPLE"]
    if not records:
        raise ValueError("no COUNTEREXAMPLE records found")

    tables = replacement_tables()
    triple_table = tables[3]
    unique = {}
    for rec in records:
        ms = tuple(tuple(x) for x in rec["ms"])
        lam = tuple(Fraction(x) for x in rec["detail"]["lam"])
        verify_opposing_pair(ms, rec["al"], rec["be"], lam, triple_table)
        unique[(ms, lam)] = (ms, lam)

    total_assignments = 0
    for ms, lam in unique.values():
        stable, checked, violation = verify_four_stability(ms, lam, tables)
        total_assignments += checked
        if not stable:
            raise ValueError(f"4-stability FAIL: {violation}")

    print("PASS: exact opposing gains and feasible complementary triple moves")
    print(f"  counterexample records: {len(records)}")
    print(f"  distinct configurations: {len({ms for ms, _ in unique})}")
    print(f"  distinct configuration/weight pairs checked: {len(unique)}")
    print("PASS: exhaustive exact 4-stability for every distinct configuration/weight pair")
    print(f"  coalition replacement assignments checked: {total_assignments}")
    print("Scope: H=(0,3,4,6,9,13), listed records only; does not check the 22 infeasibility records.")


if __name__ == "__main__":
    main()
