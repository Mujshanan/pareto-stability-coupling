#!/usr/bin/env python3
"""Independent exact Farkas branch-cover replay for 22 kink-1 records.

Usage:
  python verification/verify_kink1_infeasible22_farkas.py \
      kink1_46_pairs_exact_audit.json \
      --output kink1_22_infeasible_exact_proof.json

SciPy/HiGHS is used only to propose primal points and Farkas multipliers. Every
accepted branch point, blocking move, multiplier sign, vector identity, RHS
contradiction, and branch-cover edge is rechecked with fractions.Fraction.
A floating solver status alone is never accepted as a result.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

try:
    import scipy
    from scipy.optimize import linprog
except ImportError as exc:  # pragma: no cover - exercised in clean environments
    raise SystemExit("SciPy is required for candidate generation; pin scipy==1.17.0") from exc

H = (0, 3, 4, 6, 9, 13)
STATES = tuple((r, s) for r in range(6) for s in range(r, 6))
SOURCE_GIT_BLOB_SHA1 = "34500575ae98c0d8460d2d7bad050888da83385d"
EXPECTED_RECORDS = 22


def git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    payload = f"blob {len(data)}\0".encode("ascii") + data
    return hashlib.sha1(payload).hexdigest()


def valid_state(state) -> bool:
    return (
        isinstance(state, (list, tuple)) and len(state) == 2
        and all(isinstance(x, int) and not isinstance(x, bool) for x in state)
        and 0 <= state[0] <= state[1] <= 5
    )


def dot(vec, lam) -> Fraction:
    return sum((Fraction(a) * b for a, b in zip(vec, lam)), Fraction(0))


def frac_approx(value) -> Fraction:
    return Fraction(float(value)).limit_denominator(10**9)


def build_replacement_table(k: int):
    by_resource = defaultdict(list)
    for replacement in product(STATES, repeat=k):
        key = (sum(x[0] for x in replacement), sum(x[1] for x in replacement))
        by_resource[key].append(replacement)
    return by_resource


def reconstruct_opposing_triples(ms, al, be, by3):
    """Find complementary triples realizing al on coordinate 0 and be on 1."""
    support_al = {i for i, x in enumerate(al) if x}
    support_be = {i for i, x in enumerate(be) if x}
    if support_al & support_be:
        raise ValueError("opposing gain-vector supports overlap")
    for A in combinations(range(6), 3):
        B = tuple(i for i in range(6) if i not in A)
        if not support_al.issubset(A) or not support_be.issubset(B):
            continue
        oldA = tuple(ms[i] for i in A)
        keyA = (sum(x[0] for x in oldA), sum(x[1] for x in oldA))
        replacementA = None
        for repl in by3[keyA]:
            gain = [0] * 6
            for p, i in enumerate(A):
                gain[i] = H[repl[p][0]] - H[oldA[p][0]]
            if tuple(gain) == al:
                replacementA = repl
                break
        if replacementA is None:
            continue

        oldB = tuple(ms[i] for i in B)
        keyB = (sum(x[0] for x in oldB), sum(x[1] for x in oldB))
        replacementB = None
        for repl in by3[keyB]:
            gain = [0] * 6
            for p, i in enumerate(B):
                gain[i] = H[repl[p][1]] - H[oldB[p][1]]
            if tuple(gain) == be:
                replacementB = repl
                break
        if replacementB is not None:
            return {"A": A, "A_after": replacementA, "B": B, "B_after": replacementB}
    raise ValueError("could not reconstruct the stored complementary triple moves")


def build_homogeneous_constraints(al, be, path):
    """Build A x <= b and E x = f after scaling all strict margins to 1."""
    A, b, E, f = [], [], [], []
    for i in range(6):
        row = [0] * 6
        row[i] = -1
        A.append(row)
        b.append(-1)  # lambda_i >= 1
    A.append([-x for x in al])
    b.append(-1)      # al . lambda >= 1
    A.append([-x for x in be])
    b.append(-1)      # be . lambda >= 1
    for kind, d0, d1 in path:
        if kind == "lt0":
            A.append(list(d0))
            b.append(-1)  # d0 . lambda <= -1
        elif kind == "lt1":
            A.append(list(d1))
            b.append(-1)  # d1 . lambda <= -1
        elif kind == "eq":
            E.extend((list(d0), list(d1)))
            f.extend((0, 0))
        else:
            raise ValueError(f"unknown branch label {kind!r}")
    return A, b, E, f


def recover_exact_primal(A, b, E, f, numeric_solution):
    for denominator in (10**5, 10**7, 10**9, 10**12, 10**15):
        lam = [frac_approx(x) if denominator == 10**9 else Fraction(float(x)).limit_denominator(denominator)
               for x in numeric_solution]
        if all(sum((Fraction(a) * x for a, x in zip(row, lam)), Fraction(0)) <= rhs
               for row, rhs in zip(A, b)) and all(
            sum((Fraction(a) * x for a, x in zip(row, lam)), Fraction(0)) == rhs
            for row, rhs in zip(E, f)
        ):
            return lam
    return None


def recover_exact_farkas(A, b, E, f):
    """Find and exactly verify y>=0, free v with yA+vE=0 and yb+vf<0."""
    m, q, n = len(A), len(E), 6
    variable_count = m + 2 * q  # y, v_plus, v_minus; all nonnegative
    equality_matrix = []
    for j in range(n):
        row = [float(A[i][j]) for i in range(m)]
        row += [float(E[k][j]) for k in range(q)]
        row += [-float(E[k][j]) for k in range(q)]
        equality_matrix.append(row)
    # Normalize the nonnegative inequality multipliers by requiring sum(y)>=1.
    inequality_matrix = [[-1.0] * m + [0.0] * (2 * q)]
    result = linprog(
        [0.0] * variable_count,
        A_ub=inequality_matrix,
        b_ub=[-1.0],
        A_eq=equality_matrix,
        b_eq=[0.0] * n,
        bounds=[(0, None)] * variable_count,
        method="highs",
    )
    if not result.success:
        return None

    for denominator in (10**5, 10**7, 10**9, 10**12, 10**15):
        values = [Fraction(float(x)).limit_denominator(denominator) for x in result.x]
        y = values[:m]
        v_plus = values[m:m + q]
        v_minus = values[m + q:]
        v = [a - b_ for a, b_ in zip(v_plus, v_minus)]
        if any(x < 0 for x in y + v_plus + v_minus) or sum(y) < 1:
            continue
        vector_sum = [
            sum((y[i] * A[i][j] for i in range(m)), Fraction(0))
            + sum((v[k] * E[k][j] for k in range(q)), Fraction(0))
            for j in range(n)
        ]
        if vector_sum != [0] * n:
            continue
        rhs = sum((y[i] * b[i] for i in range(m)), Fraction(0))
        rhs += sum((v[k] * f[k] for k in range(q)), Fraction(0))
        if rhs < 0:
            return {
                "inequality_multipliers": [[i, str(x)] for i, x in enumerate(y) if x],
                "equality_multipliers": [[i, str(x)] for i, x in enumerate(v) if x],
                "rhs": str(rhs),
            }
    return None


def solve_region(al, be, path):
    A, b, E, f = build_homogeneous_constraints(al, be, path)
    result = linprog(
        [0.0] * 6,
        A_ub=A,
        b_ub=b,
        A_eq=E if E else None,
        b_eq=f if E else None,
        bounds=[(None, None)] * 6,
        method="highs",
    )
    if result.success:
        lam = recover_exact_primal(A, b, E, f, result.x)
        if lam is None:
            raise RuntimeError("ABSTAIN: numeric LP point could not be rationally recovered")
        return "FEASIBLE", lam, None
    if result.status == 2:
        certificate = recover_exact_farkas(A, b, E, f)
        if certificate is None:
            raise RuntimeError("ABSTAIN: no exact Farkas ray could be recovered")
        return "INFEASIBLE", certificate, None
    raise RuntimeError(f"ABSTAIN: LP status {result.status}: {result.message}")


def build_four_machine_blockers(ms, by4):
    """Deduplicate the feasible 4-machine delta pairs; retain one exact move per pair."""
    distinct = {}
    for Q in combinations(range(6), 4):
        old = tuple(ms[i] for i in Q)
        key = (sum(x[0] for x in old), sum(x[1] for x in old))
        for replacement in by4[key]:
            d0, d1 = [0] * 6, [0] * 6
            for p, i in enumerate(Q):
                d0[i] = H[replacement[p][0]] - H[old[p][0]]
                d1[i] = H[replacement[p][1]] - H[old[p][1]]
            d0, d1 = tuple(d0), tuple(d1)
            if any(d0) or any(d1):
                distinct.setdefault((d0, d1), (Q, replacement))
    return [(Q, replacement, d0, d1)
            for (d0, d1), (Q, replacement) in distinct.items()]


def find_best_blocker(moves, lam):
    denominator = math.lcm(*(x.denominator for x in lam))
    weights = [x.numerator * (denominator // x.denominator) for x in lam]
    best, best_score = None, None
    for Q, replacement, d0, d1 in moves:
        gain0 = sum(d0[i] * weights[i] for i in range(6))
        gain1 = sum(d1[i] * weights[i] for i in range(6))
        if gain0 >= 0 and gain1 >= 0 and (gain0 > 0 or gain1 > 0):
            score = (int(gain0 > 0 and gain1 > 0), min(gain0, gain1),
                     gain0 + gain1, max(gain0, gain1))
            if best_score is None or score > best_score:
                best_score = score
                best = (Q, replacement, d0, d1,
                        Fraction(gain0, denominator), Fraction(gain1, denominator))
    return best


def generate_tree(source_record, by3, by4, node_limit: int):
    ms = tuple(tuple(x) for x in source_record["ms"])
    al, be = tuple(source_record["al"]), tuple(source_record["be"])
    blockers = build_four_machine_blockers(ms, by4)
    stack = [([], None, None)]
    nodes = []
    while stack:
        path, parent, via = stack.pop()
        node_id = len(nodes)
        if node_id >= node_limit:
            raise RuntimeError(f"ABSTAIN: branch-cover node limit {node_limit} reached")
        status, payload, _ = solve_region(al, be, path)
        if status == "INFEASIBLE":
            nodes.append({"id": node_id, "parent": parent, "via": via,
                          "status": "INFEASIBLE", "farkas": payload})
            continue

        lam = payload
        blocking_move = find_best_blocker(blockers, lam)
        if blocking_move is None:
            raise RuntimeError("FAIL: exact positive-weight counterexample escaped the 4-machine blockers")
        Q, replacement, d0, d1, gain0, gain1 = blocking_move
        nodes.append({
            "id": node_id,
            "parent": parent,
            "via": via,
            "status": "BRANCH",
            "lambda": [str(x) for x in lam],
            "blocking_move": {
                "coalition": list(Q),
                "replacement": [list(x) for x in replacement],
                "d0": list(d0),
                "d1": list(d1),
                "gain0": str(gain0),
                "gain1": str(gain1),
            },
        })
        # The complement of the Pareto-positive cone is the union:
        # d0.lambda < 0, d1.lambda < 0, or d0.lambda=d1.lambda=0.
        stack.append((path + [("eq", d0, d1)], node_id, "eq"))
        stack.append((path + [("lt1", d0, d1)], node_id, "lt1"))
        stack.append((path + [("lt0", d0, d1)], node_id, "lt0"))

    children = defaultdict(list)
    for node in nodes:
        if node["parent"] is not None:
            children[node["parent"]].append(node["id"])
    for node in nodes:
        if node["status"] == "BRANCH":
            node["children"] = sorted(children[node["id"]])

    return {
        "status": "CERTIFIED_INFEASIBLE",
        "nodes": nodes,
        "branch_count": sum(n["status"] == "BRANCH" for n in nodes),
        "leaf_count": sum(n["status"] == "INFEASIBLE" for n in nodes),
    }


def path_for_node(nodes, node):
    path = []
    current = node
    while current["parent"] is not None:
        parent = nodes[current["parent"]]
        move = parent["blocking_move"]
        path.append((current["via"], tuple(move["d0"]), tuple(move["d1"])))
        current = parent
    path.reverse()
    return path


def verify_farkas_leaf(al, be, path, certificate):
    A, b, E, f = build_homogeneous_constraints(al, be, path)
    y, v = [Fraction(0)] * len(A), [Fraction(0)] * len(E)
    for index, value in certificate["inequality_multipliers"]:
        if not isinstance(index, int) or not 0 <= index < len(A) or y[index] != 0:
            raise ValueError("invalid or repeated Farkas inequality multiplier index")
        y[index] = Fraction(value)
    for index, value in certificate["equality_multipliers"]:
        if not isinstance(index, int) or not 0 <= index < len(E) or v[index] != 0:
            raise ValueError("invalid or repeated Farkas equality multiplier index")
        v[index] = Fraction(value)
    if any(x < 0 for x in y) or sum(y) <= 0:
        raise ValueError("Farkas inequality multipliers must be nonnegative and nonzero")
    for j in range(6):
        total = sum((y[i] * A[i][j] for i in range(len(A))), Fraction(0))
        total += sum((v[k] * E[k][j] for k in range(len(E))), Fraction(0))
        if total != 0:
            raise ValueError(f"Farkas vector identity fails in coordinate {j}")
    rhs = sum((y[i] * b[i] for i in range(len(A))), Fraction(0))
    rhs += sum((v[k] * f[k] for k in range(len(E))), Fraction(0))
    if rhs >= 0 or rhs != Fraction(certificate["rhs"]):
        raise ValueError(f"Farkas strict contradiction fails: rhs={rhs}")
    return len(certificate["inequality_multipliers"]) + len(certificate["equality_multipliers"])


def verify_tree(source_record, proof_record, by3):
    cfg, pair = source_record["surv_cfg_idx"], source_record["pair_idx"]
    ms = tuple(tuple(x) for x in source_record["ms"])
    al, be = tuple(source_record["al"]), tuple(source_record["be"])
    if (proof_record["surv_cfg_idx"], proof_record["pair_idx"]) != (cfg, pair):
        raise ValueError("proof record config/pair key mismatch")
    if proof_record["ms"] != [list(x) for x in ms] or proof_record["al"] != list(al) or proof_record["be"] != list(be):
        raise ValueError("proof record does not reproduce source states/gain vectors")
    if proof_record["reported_bnb_nodes"] != source_record["bnb_nodes"]:
        raise ValueError("historical BnB node metadata mismatch")
    if len(ms) != 6 or any(not valid_state(x) for x in ms):
        raise ValueError("invalid six-machine configuration")
    if len(al) != 6 or len(be) != 6:
        raise ValueError("opposing gain vectors must be length six")

    triple_moves = reconstruct_opposing_triples(ms, al, be, by3)
    nodes = proof_record["proof_tree"]
    if not nodes or [n["id"] for n in nodes] != list(range(len(nodes))):
        raise ValueError("proof tree node IDs are missing, duplicated, or out of order")
    if nodes[0].get("parent") is not None or nodes[0].get("via") is not None:
        raise ValueError("proof tree must have one root with no incoming branch")

    direct_children = defaultdict(list)
    for node in nodes:
        parent = node.get("parent")
        if parent is not None:
            if not isinstance(parent, int) or not 0 <= parent < node["id"]:
                raise ValueError("invalid proof-tree parent reference")
            if nodes[parent]["status"] != "BRANCH":
                raise ValueError("child points to a non-branch parent")
            direct_children[parent].append(node)

    branch_count = leaf_count = farkas_nnz = max_depth = 0
    for node in nodes:
        path = path_for_node(nodes, node)
        max_depth = max(max_depth, len(path))
        if node["status"] == "BRANCH":
            branch_count += 1
            move = node["blocking_move"]
            Q = tuple(move["coalition"])
            replacement = tuple(tuple(x) for x in move["replacement"])
            if len(Q) != 4 or len(set(Q)) != 4 or len(replacement) != 4 or any(not 0 <= i < 6 for i in Q):
                raise ValueError("branch blocker is not a four-machine coalition replacement")
            if any(not valid_state(x) for x in replacement):
                raise ValueError("branch blocker has an invalid replacement state")
            before = tuple(ms[i] for i in Q)
            for coordinate in (0, 1):
                if sum(x[coordinate] for x in before) != sum(x[coordinate] for x in replacement):
                    raise ValueError("branch blocker fails resource conservation")
            d0, d1 = [0] * 6, [0] * 6
            for p, i in enumerate(Q):
                d0[i] = H[replacement[p][0]] - H[before[p][0]]
                d1[i] = H[replacement[p][1]] - H[before[p][1]]
            if d0 != move["d0"] or d1 != move["d1"]:
                raise ValueError("branch blocker payoff-delta vector mismatch")

            lam = tuple(Fraction(x) for x in node["lambda"])
            if len(lam) != 6 or any(x < 1 for x in lam) or dot(al, lam) < 1 or dot(be, lam) < 1:
                raise ValueError("branch lambda leaves the scaled opposing-positive region")
            for kind, pd0, pd1 in path:
                if kind == "lt0" and dot(pd0, lam) > -1:
                    raise ValueError("branch lambda violates an inherited d0-negative condition")
                if kind == "lt1" and dot(pd1, lam) > -1:
                    raise ValueError("branch lambda violates an inherited d1-negative condition")
                if kind == "eq" and (dot(pd0, lam) != 0 or dot(pd1, lam) != 0):
                    raise ValueError("branch lambda violates an inherited equality condition")
            gain0, gain1 = dot(d0, lam), dot(d1, lam)
            if gain0 < 0 or gain1 < 0 or (gain0 == 0 and gain1 == 0):
                raise ValueError("stored blocker is not Pareto-positive at branch lambda")
            if gain0 != Fraction(move["gain0"]) or gain1 != Fraction(move["gain1"]):
                raise ValueError("branch blocker weighted gains mismatch")

            children = direct_children[node["id"]]
            if len(children) != 3 or {child.get("via") for child in children} != {"lt0", "lt1", "eq"}:
                raise ValueError("branch node does not exhaust its three nonblocking alternatives")
            if sorted(child["id"] for child in children) != node.get("children"):
                raise ValueError("branch child index list mismatch")
        elif node["status"] == "INFEASIBLE":
            leaf_count += 1
            if direct_children[node["id"]]:
                raise ValueError("Farkas leaf unexpectedly has children")
            farkas_nnz += verify_farkas_leaf(al, be, path, node["farkas"])
        else:
            raise ValueError(f"unexpected proof-tree status {node['status']!r}")

    if branch_count != proof_record["branch_count"] or leaf_count != proof_record["leaf_count"]:
        raise ValueError("proof-tree summary count mismatch")
    if branch_count + leaf_count != len(nodes) or sum(map(len, direct_children.values())) != len(nodes) - 1:
        raise ValueError("proof tree contains unclassified or unreachable nodes")
    return {
        "config": cfg, "pair": pair, "nodes": len(nodes),
        "branches": branch_count, "farkas_leaves": leaf_count,
        "max_depth": max_depth, "farkas_nonzeros": farkas_nnz,
        "triple_partition": {"A": list(triple_moves["A"]), "B": list(triple_moves["B"])},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audit", type=Path, nargs="?", default=Path("kink1_46_pairs_exact_audit.json"))
    parser.add_argument("--output", type=Path, default=Path("kink1_22_infeasible_exact_proof.json"))
    parser.add_argument("--node-limit", type=int, default=5000)
    parser.add_argument("--skip-source-hash", action="store_true", help="TEST ONLY: allow a reduced local source fixture")
    args = parser.parse_args()

    source_sha = git_blob_sha1(args.audit)
    if not args.skip_source_hash and source_sha != SOURCE_GIT_BLOB_SHA1:
        raise SystemExit(f"source Git blob mismatch: {source_sha}")
    if args.skip_source_hash:
        print("WARNING: source blob check skipped (test mode)", flush=True)
    audit = json.loads(args.audit.read_text(encoding="utf-8"))
    if tuple(audit.get("H", ())) != H:
        raise SystemExit("source payoff profile mismatch")
    source_records = [r for r in audit.get("records", []) if r.get("status") == "INFEASIBLE_4STABLE"]
    if len(source_records) != EXPECTED_RECORDS:
        raise SystemExit(f"expected {EXPECTED_RECORDS} INFEASIBLE_4STABLE records, got {len(source_records)}")

    by3, by4 = build_replacement_table(3), build_replacement_table(4)
    proof_records = []
    for i, rec in enumerate(source_records, 1):
        tree = generate_tree(rec, by3, by4, args.node_limit)
        if tree["status"] != "CERTIFIED_INFEASIBLE":
            raise SystemExit(f"record {i} ({rec['surv_cfg_idx']},{rec['pair_idx']}): {tree['status']}")
        proof_records.append({
            "surv_cfg_idx": rec["surv_cfg_idx"], "pair_idx": rec["pair_idx"],
            "ms": rec["ms"], "al": rec["al"], "be": rec["be"],
            "reported_bnb_nodes": rec["bnb_nodes"],
            "branch_count": tree["branch_count"], "leaf_count": tree["leaf_count"],
            "proof_tree": tree["nodes"],
        })
        print(f"  {i:02d}/22 cfg={rec['surv_cfg_idx']} pair={rec['pair_idx']}: "
              f"PASS ({len(tree['nodes'])} nodes; {tree['leaf_count']} Farkas leaves)", flush=True)

    bundle = {
        "schema": "kink1-infeasible-4stability-farkas-trees/1",
        "source": {"path": args.audit.name, "git_blob_sha1": source_sha, "payoff_H": list(H)},
        "scaling": "Every hypothetical lambda>0 with al.lambda>0 and be.lambda>0 can be scaled so lambda_i>=1, al.lambda>=1, be.lambda>=1. For each explicit Pareto-positive blocker (d0,d1), avoiding the blocker is exactly d0.lambda<0 OR d1.lambda<0 OR (d0.lambda=d1.lambda=0); a strict negative branch scales to <=-1.",
        "farkas_rule": "At each terminal leaf, nonnegative y and free v satisfy sum_i y_i A_i + sum_j v_j E_j = 0 and sum_i y_i b_i + sum_j v_j f_j < 0 for the leaf's exact rational system A x<=b, E x=f. This is an exact infeasibility certificate.",
        "records": proof_records,
    }
    args.output.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8")

    # Replay the generated proof data immediately, including source-record binding.
    source_map = {(r["surv_cfg_idx"], r["pair_idx"]): r for r in source_records}
    reports = []
    for proof in proof_records:
        key = (proof["surv_cfg_idx"], proof["pair_idx"])
        reports.append(verify_tree(source_map[key], proof, by3))
    summary = {
        "records": len(reports),
        "distinct_configs": len({x["config"] for x in reports}),
        "proof_nodes": sum(x["nodes"] for x in reports),
        "branch_nodes": sum(x["branches"] for x in reports),
        "farkas_leaves": sum(x["farkas_leaves"] for x in reports),
        "farkas_nonzeros": sum(x["farkas_nonzeros"] for x in reports),
        "max_depth": max(x["max_depth"] for x in reports),
    }
    print("PASS: source Git blob, all 22 complementary triples, and all generated proof trees replayed exactly")
    print(json.dumps(summary, indent=2, sort_keys=True))
    print(f"proof file: {args.output} ({args.output.stat().st_size} bytes)")
    print(f"SciPy candidate engine: {scipy.__version__}; every accepted primal/Farkas object was checked with Fraction.")
    print("TRUST BOUNDARY: this is an independent exact branch-cover proof, not a reproduction of the historical BnB search or its 7–13 node counts. Each branch uses one explicitly verified feasible four-machine blocker; every leaf has an exact rational Farkas contradiction.")


if __name__ == "__main__":
    main()