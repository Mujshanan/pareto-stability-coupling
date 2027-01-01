#!/usr/bin/env python3
"""Independent semantic verifier for five-machine Motzkin archive rows.

Uses only Python's standard library and exact Fraction arithmetic. Rebuilds
OPT[M], checks the branch weight-order partition, reconstructs every encoded
2/3-machine move and every abstract OPT[M] target vector from archive metadata,
checks the validity conditions for each weak/strict row kind, and verifies every
Motzkin identity exactly.

TRUST BOUNDARY: this checks the stored certificate semantics relative to the
stated finite model and the stated 4-stability consequences. It does not prove
that the exporter enumerated every possible branch/candidate; the finite
manifest/coverage audit and the mathematical OPT-to-raw-witness bridge remain
separate obligations.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path

H = (0, 0, 3, 4, 6, 7)
STATES = tuple((r, s) for r in range(6) for s in range(r, 6))
CONFIG_COUNT = 53130
EXPECTED_ARCHIVE_SHA256 = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"
EXPECTED_ROWS = 100785
EXPECTED_PROOFS = 29403
EXPECTED_MOTZKIN_CONFIGS = 4266
EXPECTED_BRANCHES = {"S1": 1116, "S2A": 3092, "S2B": 246, "S3": 11}
EXPECTED_PROOFS_BY_STAGE = {"S1": 1116, "S2A": 25732, "S2B": 2392, "S3": 163}
WEAK_KINDS = {"move_single", "move_coupled_weak", "move_equal", "lemma1", "order"}
STRICT_KINDS = {"triple_opt", "pos", "move_dom_strict", "move_coupled_strict"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def payoff_prefix(v):
    out = []
    total = 0
    for x in v:
        total += H[x]
        out.append(total)
    return tuple(out)


def build_opt_sets():
    opt = {}
    checked = 0
    for total in range(16):
        triples = sorted({
            tuple(sorted((a, b, c), reverse=True))
            for a in range(6) for b in range(6) for c in range(6)
            if a + b + c == total
        })
        kept = []
        prefix = {v: payoff_prefix(v) for v in triples}
        for v in triples:
            pv = prefix[v]
            dominated = any(
                u != v and all(a >= b for a, b in zip(prefix[u], pv))
                and prefix[u] != pv
                for u in triples
            )
            if not dominated:
                kept.append(v)
        # Independently check that every triple is weakly majorized by a kept one.
        for v in triples:
            if not any(all(a >= b for a, b in zip(prefix[u], prefix[v])) for u in kept):
                raise ValueError(f"OPT[{total}] fails weak-majorization exhaustiveness at {v}")
            checked += 1
        opt[total] = set(kept)
    return opt, checked


def valid_state(state):
    return (
        isinstance(state, (list, tuple)) and len(state) == 2
        and all(isinstance(x, int) and not isinstance(x, bool) for x in state)
        and 0 <= state[0] <= state[1] <= 5
    )


def validate_class_order(ms, cls_order, context):
    if not isinstance(cls_order, list) or not cls_order:
        raise ValueError(f"{context}: missing cls_order")
    flat = []
    rank = {}
    for group_index, group in enumerate(cls_order):
        if not isinstance(group, list) or not group:
            raise ValueError(f"{context}: empty/malformed class")
        for i in group:
            if not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < 5 or i in rank:
                raise ValueError(f"{context}: invalid/repeated machine index {i!r}")
            rank[i] = group_index
            flat.append(i)
    if set(flat) != set(range(5)):
        raise ValueError(f"{context}: cls_order is not a partition of five machines")

    # Every strict payoff-coordinate dominance relation must respect the weak
    # weight order. Incomparable states force equality and hence the same class.
    for i in range(5):
        for j in range(5):
            if i == j:
                continue
            hi0, hj0 = H[ms[i][0]], H[ms[j][0]]
            hi1, hj1 = H[ms[i][1]], H[ms[j][1]]
            if hi0 > hj0 or hi1 > hj1:
                if rank[i] > rank[j]:
                    raise ValueError(f"{context}: class order violates Lemma-1 ordering for {i},{j}")
    return flat, rank


def positive_multiple(row, target):
    if not any(target) or not any(row):
        return False
    pivot = next(i for i, value in enumerate(target) if value)
    scale = Fraction(row[pivot], target[pivot])
    return scale > 0 and all(Fraction(a) == scale * b for a, b in zip(row, target))


def reconstruct_move(ms, meta, context):
    Q, y = meta.get("Q"), meta.get("y")
    if not isinstance(Q, list) or not isinstance(y, list) or not Q or len(Q) != len(y):
        raise ValueError(f"{context}: malformed coalition/replacement lists")
    if any(not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < 5 for i in Q):
        raise ValueError(f"{context}: invalid coalition index")
    if len(set(Q)) != len(Q):
        raise ValueError(f"{context}: repeated coalition index")
    if len(Q) not in (2, 3):
        raise ValueError(f"{context}: expected a two- or three-machine move, got {len(Q)} machines")
    if any(not valid_state(state) for state in y):
        raise ValueError(f"{context}: invalid replacement state")
    for c in (0, 1):
        if sum(ms[i][c] for i in Q) != sum(state[c] for state in y):
            raise ValueError(f"{context}: replacement violates resource conservation in coordinate {c}")
    gains = []
    for c in (0, 1):
        d = [0] * 5
        for i, state in zip(Q, y):
            d[i] = H[state[c]] - H[ms[i][c]]
        gains.append(d)
    return gains


def check_row(rec, branch, wrapper, side, item, opt):
    ms = [tuple(x) for x in rec["ms"]]
    row, meta = item.get("row"), item.get("meta")
    context = f"idx={rec['idx']}, stage={branch['stage']}, side={side}, meta={meta}"
    if not isinstance(row, list) or len(row) != 5 or not all(
        isinstance(x, int) and not isinstance(x, bool) for x in row
    ):
        raise ValueError(f"{context}: malformed row vector")
    if not isinstance(meta, dict) or not isinstance(meta.get("kind"), str):
        raise ValueError(f"{context}: missing metadata kind")
    kind = meta["kind"]
    allowed = WEAK_KINDS if side == "A" else STRICT_KINDS
    if kind not in allowed:
        raise ValueError(f"{context}: row kind {kind!r} invalid on {side} side")

    if kind == "pos":
        i = meta.get("i")
        if not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < 5:
            raise ValueError(f"{context}: invalid positivity index")
        target = [int(k == i) for k in range(5)]
        if row != target:
            raise ValueError(f"{context}: positivity row reconstruction failed")
        return

    if kind in ("lemma1", "order"):
        i, j = meta.get("i"), meta.get("j")
        if not all(isinstance(k, int) and not isinstance(k, bool) and 0 <= k < 5 for k in (i, j)) or i == j:
            raise ValueError(f"{context}: invalid order indices")
        target = [int(k == i) - int(k == j) for k in range(5)]
        if row != target:
            raise ValueError(f"{context}: order row reconstruction failed")
        flat, rank = validate_class_order(ms, branch["cls_order"], context)
        if kind == "lemma1":
            if not (H[ms[i][0]] > H[ms[j][0]] or H[ms[i][1]] > H[ms[j][1]]):
                raise ValueError(f"{context}: Lemma-1 premise not supported by the states")
        elif rank[i] >= rank[j]:
            raise ValueError(f"{context}: order row contradicts branch weight order")
        return

    if kind in ("move_single", "move_equal", "move_coupled_weak", "move_dom_strict", "move_coupled_strict"):
        d0, d1 = reconstruct_move(ms, meta, context)
        c = meta.get("c", 0)
        if kind == "move_single":
            if c not in (0, 1) or any(d1 if c == 0 else d0) or not any(d0 if c == 0 else d1):
                raise ValueError(f"{context}: move_single does not have exactly one active coordinate")
            target = [-x for x in (d0 if c == 0 else d1)]
        elif kind == "move_equal":
            if d0 != d1 or not any(d0):
                raise ValueError(f"{context}: move_equal coordinates are not equal and nonzero")
            target = [-x for x in d0]
        elif kind in ("move_coupled_weak", "move_coupled_strict"):
            if c not in (0, 1):
                raise ValueError(f"{context}: invalid coupled base coordinate")
            base = d0 if c == 0 else d1
            target_gain = d1 if c == 0 else d0
            flat, _ = validate_class_order(ms, branch["cls_order"], context)
            prefix = []
            running = 0
            for i in flat:
                running += base[i]
                prefix.append(running)
            if not all(x >= 0 for x in prefix):
                raise ValueError(f"{context}: coupled base gain lacks nonnegative Abel prefixes")
            if kind == "move_coupled_strict" and not any(x > 0 for x in prefix):
                raise ValueError(f"{context}: coupled base gain lacks strict Abel prefix")
            target = [-x for x in target_gain]
        elif kind == "move_dom_strict":
            if c not in (0, 1):
                raise ValueError(f"{context}: invalid dominated coordinate")
            small = d0 if c == 0 else d1
            big = d1 if c == 0 else d0
            if not (all(a >= b for a, b in zip(big, small)) and any(a > b for a, b in zip(big, small))):
                raise ValueError(f"{context}: strict coordinate-dominance premise fails")
            target = [-x for x in small]
        else:
            raise AssertionError("unreachable row kind")
        if not positive_multiple(row, target):
            raise ValueError(f"{context}: row is not a positive multiple of the derived stability inequality")
        return

    if kind == "triple_opt":
        c = meta.get("c")
        Q = meta.get("Q_ord")
        u = meta.get("u")
        if c not in (0, 1) or not isinstance(Q, list) or len(Q) != 3 or len(set(Q)) != 3:
            raise ValueError(f"{context}: malformed OPT target coordinate/coalition")
        if any(not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < 5 for i in Q):
            raise ValueError(f"{context}: invalid OPT coalition indices")
        if not isinstance(u, list) or len(u) != 3 or any(not isinstance(x, int) or isinstance(x, bool) or not 0 <= x <= 5 for x in u):
            raise ValueError(f"{context}: malformed OPT triple")
        flat, rank = validate_class_order(ms, branch["cls_order"], context)
        if [rank[i] for i in Q] != sorted(rank[i] for i in Q):
            raise ValueError(f"{context}: OPT coalition is not ordered by the branch classes")
        M = sum(ms[i][c] for i in Q)
        if sum(u) != M or tuple(u) not in opt[M]:
            raise ValueError(f"{context}: OPT triple is not a member of OPT[{M}]")
        target = [0] * 5
        for i, value in zip(Q, u):
            target[i] = H[value] - H[ms[i][c]]
        if row != target:
            raise ValueError(f"{context}: triple_opt row reconstruction failed")
        return

    raise ValueError(f"{context}: unhandled premise kind")


def verify_motzkin(proof, context):
    if not isinstance(proof, dict) or set(proof) != {"A", "B"}:
        raise ValueError(f"{context}: malformed Motzkin object")
    if not isinstance(proof["A"], list) or not isinstance(proof["B"], list) or not proof["B"]:
        raise ValueError(f"{context}: missing weak/strict rows")
    total = [Fraction(0)] * 5
    for side in ("A", "B"):
        for item in proof[side]:
            coeff = item.get("coeff")
            if not isinstance(coeff, int) or isinstance(coeff, bool) or coeff <= 0:
                raise ValueError(f"{context}: invalid Motzkin coefficient {coeff!r}")
            row = item.get("row")
            if not isinstance(row, list) or len(row) != 5:
                raise ValueError(f"{context}: invalid Motzkin row shape")
            for j in range(5):
                total[j] += coeff * row[j]
    if any(total):
        raise ValueError(f"{context}: Motzkin identity fails exactly: {total}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path, help="certificates_5m.jsonl.gz")
    args = parser.parse_args()
    if sha256(args.archive) != EXPECTED_ARCHIVE_SHA256:
        raise ValueError("Certificate archive SHA-256 differs from the audited source")

    opt, n_opt_checked = build_opt_sets()
    universe = [tuple(STATES[i] for i in indices) for indices in combinations_with_replacement(range(21), 5)]
    if len(universe) != CONFIG_COUNT:
        raise ValueError("Canonical five-machine universe has wrong size")

    seen = set()
    category_counts = Counter()
    stage_counts = Counter()
    proof_counts = Counter()
    row_counts = Counter()
    motzkin_configs = 0
    proofs_total = 0
    for line_no, line in enumerate(gzip.open(args.archive, "rt", encoding="utf-8"), 1):
        rec = json.loads(line)
        idx = rec.get("idx")
        if not isinstance(idx, int) or isinstance(idx, bool) or not 0 <= idx < CONFIG_COUNT or idx in seen:
            raise ValueError(f"Archive line {line_no}: invalid/duplicate configuration index {idx!r}")
        seen.add(idx)
        ms = tuple(tuple(state) for state in rec.get("ms", []))
        if ms != universe[idx]:
            raise ValueError(f"Archive line {line_no}: index-to-multiset mismatch at {idx}")
        category = rec.get("type")
        if category not in {"UNCOND_2", "LEMMA1_2", "UNIV_3", "NO_OPPOSING_MARGINAL", "MOTZKIN"}:
            raise ValueError(f"Archive line {line_no}: unknown category {category!r}")
        category_counts[category] += 1
        if category != "MOTZKIN":
            if rec.get("branches"):
                raise ValueError(f"Archive line {line_no}: non-MOTZKIN record unexpectedly has branches")
            continue
        motzkin_configs += 1
        branches = rec.get("branches")
        if not isinstance(branches, list) or not branches:
            raise ValueError(f"Archive line {line_no}: MOTZKIN record has no branches")
        for branch_no, branch in enumerate(branches, 1):
            stage = branch.get("stage")
            if stage not in EXPECTED_BRANCHES:
                raise ValueError(f"idx={idx}: unknown branch stage {stage!r}")
            validate_class_order(ms, branch.get("cls_order"), f"idx={idx}, branch={branch_no}")
            stage_counts[stage] += 1
            if "proof" in branch:
                wrappers = [{"proof": branch["proof"]}]
            elif "proofs" in branch:
                wrappers = branch["proofs"]
            else:
                wrappers = []
                for key in ("proofs_2a", "proofs_2b", "proofs_3"):
                    payload = branch.get(key, [])
                    if not isinstance(payload, list):
                        raise ValueError(f"idx={idx}, branch={branch_no}: malformed {key}")
                    wrappers.extend(payload)
            if not wrappers:
                raise ValueError(f"idx={idx}, branch={branch_no}: missing proof payload")
            for proof_no, wrapper in enumerate(wrappers, 1):
                proof = wrapper.get("proof")
                context = f"idx={idx}, stage={stage}, branch={branch_no}, proof={proof_no}"
                verify_motzkin(proof, context)
                proof_counts[stage] += 1
                proofs_total += 1
                for side in ("A", "B"):
                    for item in proof[side]:
                        check_row(rec, branch, wrapper, side, item, opt)
                        row_counts[(side, item["meta"]["kind"])] += 1

    if seen != set(range(CONFIG_COUNT)):
        raise ValueError(f"Configuration partition incomplete: missing {CONFIG_COUNT-len(seen)}")
    expected_categories = {
        "UNCOND_2": 39371,
        "LEMMA1_2": 5421,
        "UNIV_3": 2636,
        "NO_OPPOSING_MARGINAL": 1436,
        "MOTZKIN": 4266,
    }
    if dict(category_counts) != expected_categories:
        raise ValueError(f"Category counts mismatch: {dict(category_counts)}")
    if dict(stage_counts) != EXPECTED_BRANCHES:
        raise ValueError(f"Branch counts mismatch: {dict(stage_counts)}")
    if dict(proof_counts) != EXPECTED_PROOFS_BY_STAGE or proofs_total != EXPECTED_PROOFS:
        raise ValueError(f"Proof counts mismatch: {dict(proof_counts)} / {proofs_total}")
    if sum(row_counts.values()) != EXPECTED_ROWS:
        raise ValueError(f"Premise row count mismatch: {sum(row_counts.values())}")

    print(f"PASS: OPT[M] weak-majorization exhaustiveness ({n_opt_checked} triples).")
    print(f"PASS: canonical configuration archive partition ({len(seen):,}/{CONFIG_COUNT:,}).")
    print(f"PASS: branch counts {dict(stage_counts)}.")
    print(f"PASS: all {proofs_total:,} Motzkin identities exact; all {sum(row_counts.values()):,} rows semantically reconstructed.")
    print("Row counts:")
    for (side, kind), count in sorted(row_counts.items()):
        print(f"  {side:1s} {kind:24s} {count:6,d}")
    print("TRUST BOUNDARY: this validates every stored row and certificate under the stated five-machine model, including the exact OPT[M] targets. It does not by itself prove the exporter searched every possible ordering/branch or complete the OPT-to-raw-feasible-witness reduction.")


if __name__ == "__main__":
    main()
