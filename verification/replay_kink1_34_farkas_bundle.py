#!/usr/bin/env python3
"""Standard-library exact replay of the 34 kink-1 branch-cover proof trees.

Usage:
  python verification/replay_kink1_34_farkas_bundle.py \
      kink1_46_pairs_exact_audit.json kink1_34_exact_farkas_proof.json.gz

Checks the original audit Git blob, all 34 source record bindings, both
complementary triple moves for every record, every explicit feasible four-machine
blocking move, the 3-way branch cover, and every exact rational Farkas leaf.
No LP solver is used by this replay checker.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

H = (0, 3, 4, 6, 9, 13)
STATES = tuple((r, s) for r in range(6) for s in range(r, 6))
SOURCE_GIT_BLOB_SHA1 = "34500575ae98c0d8460d2d7bad050888da83385d"
EXPECTED_STATUS_COUNTS = {"INFEASIBLE_4STABLE": 22, "REFUTED_234M_RESTRICTED": 12}


def git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def read_bundle(path: Path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        return json.load(stream)


def valid_state(state) -> bool:
    return (
        isinstance(state, (list, tuple)) and len(state) == 2
        and all(isinstance(x, int) and not isinstance(x, bool) for x in state)
        and 0 <= state[0] <= state[1] <= 5
    )


def dot(vec, lam) -> Fraction:
    return sum((Fraction(a) * b for a, b in zip(vec, lam)), Fraction(0))


def reconstruct_opposing_triples(ms, al, be, by3):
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
    raise ValueError("could not reconstruct the source complementary triple moves")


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


def homogeneous_constraints(al, be, path):
    A, b, E, f = [], [], [], []
    for i in range(6):
        row = [0] * 6
        row[i] = -1
        A.append(row)
        b.append(-1)  # lambda_i >= 1
    A.append([-x for x in al])
    b.append(-1)      # al.lambda >= 1
    A.append([-x for x in be])
    b.append(-1)      # be.lambda >= 1
    for kind, d0, d1 in path:
        if kind == "lt0":
            A.append(list(d0))
            b.append(-1)
        elif kind == "lt1":
            A.append(list(d1))
            b.append(-1)
        elif kind == "eq":
            E.extend((list(d0), list(d1)))
            f.extend((0, 0))
        else:
            raise ValueError(f"unknown branch label {kind!r}")
    return A, b, E, f


def verify_farkas_leaf(al, be, path, certificate):
    A, b, E, f = homogeneous_constraints(al, be, path)
    y, v = [Fraction(0)] * len(A), [Fraction(0)] * len(E)
    for index, value in certificate["inequality_multipliers"]:
        if not isinstance(index, int) or not 0 <= index < len(A) or y[index] != 0:
            raise ValueError("invalid/repeated Farkas inequality multiplier index")
        y[index] = Fraction(value)
    for index, value in certificate["equality_multipliers"]:
        if not isinstance(index, int) or not 0 <= index < len(E) or v[index] != 0:
            raise ValueError("invalid/repeated Farkas equality multiplier index")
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


def verify_record(source_record, proof_record, by3):
    cfg, pair = source_record["surv_cfg_idx"], source_record["pair_idx"]
    if proof_record.get("source_status") != source_record.get("status"):
        raise ValueError("source classification label mismatch")
    if (proof_record["surv_cfg_idx"], proof_record["pair_idx"]) != (cfg, pair):
        raise ValueError("proof config/pair key mismatch")
    ms = tuple(tuple(x) for x in source_record["ms"])
    al, be = tuple(source_record["al"]), tuple(source_record["be"])
    if proof_record["ms"] != [list(x) for x in ms] or proof_record["al"] != list(al) or proof_record["be"] != list(be):
        raise ValueError("proof record does not reproduce source states/gain vectors")
    if proof_record.get("reported_bnb_nodes") != source_record.get("bnb_nodes"):
        raise ValueError("historical BnB node metadata mismatch")
    if len(ms) != 6 or any(not valid_state(x) for x in ms) or len(al) != 6 or len(be) != 6:
        raise ValueError("invalid source configuration or opposing gain vectors")

    triple = reconstruct_opposing_triples(ms, al, be, by3)
    nodes = proof_record["proof_tree"]
    if not nodes or [n["id"] for n in nodes] != list(range(len(nodes))):
        raise ValueError("proof tree node IDs missing, duplicated, or out of order")
    if nodes[0].get("parent") is not None or nodes[0].get("via") is not None:
        raise ValueError("proof tree must have one root")
    direct_children = defaultdict(list)
    for node in nodes:
        parent = node.get("parent")
        if parent is not None:
            if not isinstance(parent, int) or not 0 <= parent < node["id"]:
                raise ValueError("invalid parent reference")
            if nodes[parent]["status"] != "BRANCH":
                raise ValueError("child has a non-branch parent")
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
                raise ValueError("invalid branch replacement state")
            before = tuple(ms[i] for i in Q)
            for c in (0, 1):
                if sum(x[c] for x in before) != sum(x[c] for x in replacement):
                    raise ValueError("branch blocker violates resource conservation")
            d0, d1 = [0] * 6, [0] * 6
            for p, i in enumerate(Q):
                d0[i] = H[replacement[p][0]] - H[before[p][0]]
                d1[i] = H[replacement[p][1]] - H[before[p][1]]
            if d0 != move["d0"] or d1 != move["d1"]:
                raise ValueError("branch payoff delta mismatch")
            lam = tuple(Fraction(x) for x in node["lambda"])
            if len(lam) != 6 or any(x < 1 for x in lam) or dot(al, lam) < 1 or dot(be, lam) < 1:
                raise ValueError("branch lambda outside scaled opposing-positive region")
            for kind, pd0, pd1 in path:
                if kind == "lt0" and dot(pd0, lam) > -1:
                    raise ValueError("branch lambda violates inherited d0<0 branch")
                if kind == "lt1" and dot(pd1, lam) > -1:
                    raise ValueError("branch lambda violates inherited d1<0 branch")
                if kind == "eq" and (dot(pd0, lam) != 0 or dot(pd1, lam) != 0):
                    raise ValueError("branch lambda violates inherited equality branch")
            gain0, gain1 = dot(d0, lam), dot(d1, lam)
            if gain0 < 0 or gain1 < 0 or (gain0 == 0 and gain1 == 0):
                raise ValueError("stored blocker is not Pareto-positive")
            if gain0 != Fraction(move["gain0"]) or gain1 != Fraction(move["gain1"]):
                raise ValueError("stored blocker gains mismatch")
            children = direct_children[node["id"]]
            if len(children) != 3 or {x.get("via") for x in children} != {"lt0", "lt1", "eq"}:
                raise ValueError("branch does not have all three nonblocking alternatives")
            if sorted(x["id"] for x in children) != node.get("children"):
                raise ValueError("branch child ID list mismatch")
        elif node["status"] == "INFEASIBLE":
            leaf_count += 1
            if direct_children[node["id"]]:
                raise ValueError("Farkas leaf unexpectedly has children")
            farkas_nnz += verify_farkas_leaf(al, be, path, node["farkas"])
        else:
            raise ValueError(f"unexpected proof-tree status {node['status']!r}")

    if branch_count != proof_record["branch_count"] or leaf_count != proof_record["leaf_count"]:
        raise ValueError("proof tree count mismatch")
    if branch_count + leaf_count != len(nodes) or sum(map(len, direct_children.values())) != len(nodes) - 1:
        raise ValueError("unclassified or unreachable proof-tree nodes")
    return {
        "config": cfg, "pair": pair, "status": source_record["status"],
        "nodes": len(nodes), "branches": branch_count, "farkas_leaves": leaf_count,
        "max_depth": max_depth, "farkas_nonzeros": farkas_nnz,
        "triple_partition": {"A": list(triple["A"]), "B": list(triple["B"])},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audit", type=Path, nargs="?", default=Path("kink1_46_pairs_exact_audit.json"))
    parser.add_argument("proofs", type=Path, nargs="?", default=Path("verification/kink1_34_exact_farkas_proof.json.gz"))
    parser.add_argument("--skip-source-hash", action="store_true", help="test a reduced local source stub; never use in CI")
    args = parser.parse_args()
    source_sha = git_blob_sha1(args.audit)
    if not args.skip_source_hash and source_sha != SOURCE_GIT_BLOB_SHA1:
        raise SystemExit(f"source Git blob SHA-1 mismatch: {source_sha}")
    audit = json.loads(args.audit.read_text(encoding="utf-8"))
    bundle = read_bundle(args.proofs)
    if tuple(audit.get("H", ())) != H or tuple(bundle["source"]["payoff_H"]) != H:
        raise SystemExit("payoff profile mismatch")
    if not args.skip_source_hash and bundle["source"]["git_blob_sha1"] != source_sha:
        raise SystemExit("proof bundle is not bound to the source Git blob")

    source_records = [r for r in audit.get("records", []) if r.get("status") in EXPECTED_STATUS_COUNTS]
    status_counts = {s: sum(r.get("status") == s for r in source_records) for s in EXPECTED_STATUS_COUNTS}
    proof_records = bundle.get("records", [])
    if len(source_records) != 34 or len(proof_records) != 34 or status_counts != EXPECTED_STATUS_COUNTS:
        raise SystemExit(f"source/proof record counts mismatch: {status_counts}")
    source_map = {(r["surv_cfg_idx"], r["pair_idx"]): r for r in source_records}
    proof_keys = [(r["surv_cfg_idx"], r["pair_idx"]) for r in proof_records]
    if len(set(proof_keys)) != 34 or set(proof_keys) != set(source_map):
        raise SystemExit("proof records do not bijectively bind to the 34 source records")

    by3 = defaultdict(list)
    for replacement in product(STATES, repeat=3):
        key = (sum(x[0] for x in replacement), sum(x[1] for x in replacement))
        by3[key].append(replacement)
    results = []
    for proof in proof_records:
        key = (proof["surv_cfg_idx"], proof["pair_idx"])
        results.append(verify_record(source_map[key], proof, by3))

    summary = {
        "records": len(results),
        "source_status_counts": status_counts,
        "distinct_configs": len({x["config"] for x in results}),
        "proof_nodes": sum(x["nodes"] for x in results),
        "branch_nodes": sum(x["branches"] for x in results),
        "farkas_leaves": sum(x["farkas_leaves"] for x in results),
        "farkas_nonzeros": sum(x["farkas_nonzeros"] for x in results),
        "max_depth": max(x["max_depth"] for x in results),
    }
    if summary != bundle["summary"]:
        raise SystemExit(f"proof-bundle summary mismatch: {summary}")
    if args.skip_source_hash:
        print("PASS: all 34 reduced-stub source records match the proof bundle (source-hash check skipped for local stub test only)")
    else:
        print("PASS: original audit Git blob and all 34 source records bound exactly")
    print("PASS: all 34 opposing complementary-triple moves reconstructed")
    print("PASS: every explicit four-machine blocker checked for state validity and both resource totals")
    print("PASS: all 1,403 branch nodes have an exhaustive three-way avoidance split")
    print("PASS: all 2,840 terminal rational Farkas contradictions verified")
    print(json.dumps(summary, indent=2, sort_keys=True))
    print("TRUST BOUNDARY: these are independent exact branch-cover proofs, not a reproduction of the historical BnB/Motzkin search or its reported node counts. Each branch uses one explicitly verified feasible four-machine blocker; each terminal leaf is an exact rational Farkas contradiction. The 12 COUNTEREXAMPLE records are a separate, already verified classification.")


if __name__ == "__main__":
    raise SystemExit(main())