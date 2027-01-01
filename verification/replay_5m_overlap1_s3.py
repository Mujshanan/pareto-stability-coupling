#!/usr/bin/env python3
"""Independent exact replay of overlap-one S3 bridge-cancellation proofs.

Usage: python replay_5m_overlap1_s3.py certificates_5m.jsonl.gz

This script audits only explicit S3 proof_3 records whose two triple supports
intersect in exactly one machine. It is not the full overlap-one candidate-pair miner.
"""
from __future__ import annotations
import argparse, gzip, hashlib, json
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

H = (0, 0, 3, 4, 6, 7)
EXPECTED_SHA256 = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"
EXPECTED_FIXTURE_SHA256 = "66cb9015f52bbc005117b598994550164f221c8b4afbddd71b42a37362c55861"
SOURCE_ARCHIVE_SHA256 = EXPECTED_SHA256


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def opt_sets():
    out = {}
    for M in range(16):
        triples = sorted({tuple(sorted(t, reverse=True)) for t in product(range(6), repeat=3) if sum(t) == M})
        prefix = {t: tuple(sum(H[t[k]] for k in range(j + 1)) for j in range(3)) for t in triples}
        kept = set()
        for v in triples:
            if not any(u != v and all(a >= b for a, b in zip(prefix[u], prefix[v])) and prefix[u] != prefix[v] for u in triples):
                kept.add(v)
        for v in triples:
            assert any(all(a >= b for a, b in zip(prefix[u], prefix[v])) for u in kept)
        out[M] = kept
    return out


def check_coeff(item):
    c = item.get("coeff")
    assert isinstance(c, int) and not isinstance(c, bool) and c > 0
    row = item.get("row")
    assert isinstance(row, list) and len(row) == 5 and all(isinstance(x, int) and not isinstance(x, bool) for x in row)
    assert isinstance(item.get("meta"), dict)
    return c, row, item["meta"]


def state_ok(x):
    return isinstance(x, (list, tuple)) and len(x) == 2 and all(isinstance(v, int) and not isinstance(v, bool) for v in x) and 0 <= x[0] <= x[1] <= 5


def move_deltas(ms, meta):
    Q, y = meta["Q"], meta["y"]
    assert isinstance(Q, list) and len(Q) in (2, 3) and len(Q) == len(y)
    assert len(set(Q)) == len(Q) and all(isinstance(i, int) and 0 <= i < 5 for i in Q)
    assert all(state_ok(s) for s in y)
    for c in (0, 1):
        assert sum(ms[i][c] for i in Q) == sum(s[c] for s in y)
    d = []
    for c in (0, 1):
        v = [0] * 5
        for i, s in zip(Q, y):
            v[i] = H[s[c]] - H[ms[i][c]]
        d.append(v)
    return d[0], d[1]


def positive_multiple(row, target):
    if not any(target) or not any(row):
        return False
    k = next(i for i, x in enumerate(target) if x)
    scale = Fraction(row[k], target[k])
    return scale > 0 and all(Fraction(a) == scale * b for a, b in zip(row, target))


def verify_proof(ms, branch, q, opt):
    A, B = q["proof"]["A"], q["proof"]["B"]
    assert len(B) == 2
    assert all(x["meta"]["kind"] == "triple_opt" for x in B)
    assert all(x["meta"]["kind"] in {"lemma1", "order", "move_equal"} for x in A)
    assert [x["meta"]["c"] for x in B] == [0, 1]
    assert B[0]["meta"]["Q_ord"] == q["Q0_ord"]
    assert B[1]["meta"]["Q_ord"] == q["Q1_ord"]
    assert len(set(q["Q0_ord"]) | set(q["Q1_ord"])) == 5

    rank = {}
    for group_index, group in enumerate(branch["cls_order"]):
        for i in group:
            assert i not in rank and 0 <= i < 5
            rank[i] = group_index
    assert set(rank) == set(range(5))
    # Independently validate the full branch weight-class order against
    # every strict payoff-coordinate dominance relation.
    for i in range(5):
        for j in range(5):
            if i == j:
                continue
            if H[ms[i][0]] > H[ms[j][0]] or H[ms[i][1]] > H[ms[j][1]]:
                assert rank[i] <= rank[j]

    # Bind the proof wrapper's compact u/v fields to the exact strict-side
    # triple_opt metadata, not merely to a matching vector identity.
    assert B[0]["meta"]["u"] == q["u"]
    assert B[1]["meta"]["u"] == q["v"]

    a_sum = [0] * 5
    b_sum = [0] * 5
    row_kinds = Counter()
    for item in A:
        coeff, row, meta = check_coeff(item)
        kind = meta["kind"]
        row_kinds[kind] += 1
        if kind in {"lemma1", "order"}:
            i, j = meta["i"], meta["j"]
            assert 0 <= i < 5 and 0 <= j < 5 and i != j
            target = [int(k == i) - int(k == j) for k in range(5)]
            assert row == target
            if kind == "lemma1":
                assert H[ms[i][0]] > H[ms[j][0]] or H[ms[i][1]] > H[ms[j][1]]
            else:
                assert rank[i] < rank[j]
        elif kind == "move_equal":
            d0, d1 = move_deltas(ms, meta)
            assert d0 == d1 and any(d0)
            assert positive_multiple(row, [-x for x in d0])
        else:
            raise AssertionError(kind)
        for k in range(5):
            a_sum[k] += coeff * row[k]

    for item in B:
        coeff, row, meta = check_coeff(item)
        c, Q, u = meta["c"], meta["Q_ord"], meta["u"]
        assert c in (0, 1) and len(Q) == len(set(Q)) == len(u) == 3
        assert all(0 <= i < 5 for i in Q) and all(0 <= x <= 5 for x in u)
        assert [rank[i] for i in Q] == sorted(rank[i] for i in Q)
        M = sum(ms[i][c] for i in Q)
        assert sum(u) == M and tuple(u) in opt[M]
        target = [0] * 5
        for i, value in zip(Q, u):
            target[i] = H[value] - H[ms[i][c]]
        assert row == target
        for k in range(5):
            b_sum[k] += coeff * row[k]

    assert [a + b for a, b in zip(a_sum, b_sum)] == [0] * 5
    assert a_sum == [-x for x in b_sum]
    return {"A_terms": len(A), "B_terms": len(B), "A_kinds": dict(row_kinds), "A_sum": a_sum, "B_sum": b_sum}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("archive", type=Path)
    ap.add_argument("--fixture", action="store_true", help="read the committed S3-only JSONL fixture instead of the full gzip archive")
    ap.add_argument("--output", type=Path, default=Path("verification/overlap1_s3_bridge_replay.json"))
    args = ap.parse_args()
    sha = digest(args.archive)
    expected_sha = EXPECTED_FIXTURE_SHA256 if args.fixture else EXPECTED_SHA256
    if sha != expected_sha:
        raise SystemExit(f"input SHA mismatch: {sha}; expected {expected_sha}")
    opt = opt_sets()
    s3_branches, all_s3_proofs, overlap1 = [], [], []
    overlap_counts = Counter()
    opener = open if args.fixture else gzip.open
    with opener(args.archive, "rt", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            if rec.get("type") != "MOTZKIN":
                continue
            for bi, branch in enumerate(rec.get("branches", [])):
                if branch.get("stage") != "S3":
                    continue
                s3_branches.append((rec, bi, branch))
                for pi, q in enumerate(branch.get("proofs_3", [])):
                    all_s3_proofs.append((rec, bi, pi, branch, q))
                    ov = len(set(q["Q0_ord"]) & set(q["Q1_ord"]))
                    overlap_counts[ov] += 1
                    if ov == 1:
                        overlap1.append((rec, bi, pi, branch, q))
    if len(s3_branches) != 11 or len(all_s3_proofs) != 20 or len(overlap1) != 10:
        raise SystemExit(f"unexpected S3 coverage: branches={len(s3_branches)}, proofs3={len(all_s3_proofs)}, overlap1={len(overlap1)}")

    records = []
    for rec, bi, pi, branch, q in overlap1:
        result = verify_proof([tuple(x) for x in rec["ms"]], branch, q, opt)
        records.append({"config_idx": rec["idx"], "branch_index": branch.get("source_branch_index", bi), "proof_index": pi,
                        "Q0_ord": q["Q0_ord"], "Q1_ord": q["Q1_ord"],
                        "intersection": sorted(set(q["Q0_ord"]) & set(q["Q1_ord"])),
                        "union": sorted(set(q["Q0_ord"]) | set(q["Q1_ord"])),
                        **result})

    report = {
        "schema": "five-machine-overlap-one-s3-bridge-replay/1",
        "source": {"archive": args.archive.name, "bytes": args.archive.stat().st_size, "sha256": sha,
                   "source_archive_sha256": SOURCE_ARCHIVE_SHA256 if args.fixture else None,
                   "input_kind": "S3-only extracted fixture" if args.fixture else "full compressed archive"},
        "scope": "Only explicit proofs_3 in S3 branches whose Q0_ord and Q1_ord supports intersect in exactly one machine; not the full overlap-one candidate-pair miner. Fixture mode verifies the 11 extracted S3 branch records only and does not establish that the source archive contains no additional S3 records.",
        "counts": {"S3_branches": len(s3_branches), "explicit_proofs3": len(all_s3_proofs),
                   "proofs_by_support_intersection": dict(sorted(overlap_counts.items())),
                   "overlap_one_proofs_verified": len(records),
                   "distinct_overlap_one_configs": len({x["config_idx"] for x in records})},
        "bridge_rule": "Each selected proof has exactly two strict-side triple_opt rows, one for coordinate 0 and one for coordinate 1, with triple supports intersecting in one machine and unioning to all five machines. Its weak-side rows are lemma1/order/move_equal; their exact positive-integer combination equals the negative of the two OPT-row combination.",
        "records": records,
        "result": "PASS"}
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("PASS: overlap-one explicit S3 bridge-cancellation proofs")
    print(json.dumps(report["counts"], indent=2, sort_keys=True))
    print(f"report: {args.output}")


if __name__ == "__main__":
    main()
