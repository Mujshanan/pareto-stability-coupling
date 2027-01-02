#!/usr/bin/env python3
"""Exact checker for supplied UNIV_3 triple-blocker witnesses.

This validates the archived record binding, exact rational simplex vertices as
provided, move feasibility, recomputed payoff gains, vertexwise Pareto
nonnegativity, and the zero-total-gain face test. It does NOT certify that the
vertex list or candidate-generation process is complete.
"""
import argparse, gzip, hashlib, json
from fractions import Fraction
from pathlib import Path

H = (0, 0, 3, 4, 6, 7)
ARCHIVE_SHA256 = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def rat(x):
    if not isinstance(x, str):
        raise ValueError("rational coordinates must be strings")
    return Fraction(x)

def gains(old, new):
    if len(old) != 3 or len(new) != 3:
        raise ValueError("a triple move needs three old/new states")
    for s in old + new:
        if len(s) != 2 or not (0 <= s[0] <= s[1] <= 5):
            raise ValueError("invalid state")
    return ([H[b[0]]-H[a[0]] for a,b in zip(old,new)],
            [H[b[1]]-H[a[1]] for a,b in zip(old,new)])

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", required=True)
    p.add_argument("--search", required=True)
    p.add_argument("--pairwise", required=True)
    args = p.parse_args()
    ah = digest(args.archive)
    if ah != ARCHIVE_SHA256:
        raise SystemExit("ABSTAIN: unexpected archive SHA-256: " + ah)
    archive = {}
    with gzip.open(args.archive, "rt", encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip(): continue
            r = json.loads(line); i = r.get("idx")
            if not isinstance(i, int) or i in archive:
                raise SystemExit(f"ABSTAIN: malformed/duplicate archive index at line {n}")
            archive[i] = r
    data = json.load(open(args.search, encoding="utf-8"))
    pairwise = json.load(open(args.pairwise, encoding="utf-8"))
    if data.get("archive_sha256") != ah:
        raise SystemExit("ABSTAIN: search/archive identity mismatch")
    rows = data.get("records")
    expected = set(pairwise["pairwise_feasible_record_indices"])
    if not isinstance(rows, list) or len(rows) != 630:
        raise SystemExit("ABSTAIN: expected 630 pairwise-feasible rows")
    ids = [r.get("idx") for r in rows]
    if len(set(ids)) != len(ids) or set(ids) != expected:
        raise SystemExit("ABSTAIN: row IDs differ from pairwise feasible universe")

    n_records = n_moves = n_vertices = n_zero = n_candidates = 0
    for row in rows:
        idx = row["idx"]; n_candidates += row.get("candidate_count", 0)
        rec = archive.get(idx)
        if rec is None or rec.get("type") != "UNIV_3":
            raise SystemExit(f"FAIL {idx}: missing/non-UNIV_3 archive record")
        vertices = [[rat(x) for x in v] for v in row.get("vertices", [])]
        if not vertices:
            raise SystemExit(f"FAIL {idx}: missing vertices")
        for v in vertices:
            if len(v) != 5 or any(x < 0 for x in v) or sum(v) != 1:
                raise SystemExit(f"FAIL {idx}: invalid normalized nonnegative vertex")
        moves = row.get("blockers", [])
        if moves: n_records += 1
        for m in moves:
            n_moves += 1
            support, old, new = m.get("support"), m.get("old"), m.get("new")
            if (not isinstance(support, list) or len(support) != 3 or
                len(set(support)) != 3 or any(type(i) is not int or i < 0 or i >= 5 for i in support)):
                raise SystemExit(f"FAIL {idx}: invalid support")
            if [rec["ms"][i] for i in support] != old:
                raise SystemExit(f"FAIL {idx}: old states do not bind to archive")
            if (sum(s[0] for s in old) != sum(s[0] for s in new) or
                sum(s[1] for s in old) != sum(s[1] for s in new)):
                raise SystemExit(f"FAIL {idx}: resource totals not preserved")
            a,b = gains(old,new); G0=[0]*5; G1=[0]*5
            for j,i in enumerate(support): G0[i]=a[j]; G1[i]=b[j]
            if list(map(str,G0)) != m.get("g0") or list(map(str,G1)) != m.get("g1"):
                raise SystemExit(f"FAIL {idx}: supplied gain vectors do not replay")
            vals=[]
            for v in vertices:
                x=sum((v[i]*G0[i] for i in range(5)), Fraction(0))
                y=sum((v[i]*G1[i] for i in range(5)), Fraction(0))
                vals.append((x,y)); n_vertices += 1
            if any(x < 0 or y < 0 for x,y in vals):
                raise SystemExit(f"FAIL {idx}: negative Pareto gain at supplied vertex")
            zero=[vertices[k] for k,(x,y) in enumerate(vals) if x+y == 0]
            n_zero += 1
            # With both gains nonnegative at every vertex, the zero face is the
            # convex hull of zero-total vertices. Its convex hull has a strictly
            # positive point iff every coordinate occurs positively in some
            # zero-total vertex; averaging those vertices gives the point.
            if zero and all(any(v[j] > 0 for v in zero) for j in range(5)):
                raise SystemExit(f"FAIL {idx}: zero face contains a strictly positive weight")
    print("PASS: supplied witness checks")
    print("archive_sha256:", ah)
    print("pairwise_feasible_records:", len(rows))
    print("candidate_count_field_sum:", n_candidates)
    print("blocker_records:", n_records)
    print("labelled_blocker_moves:", n_moves)
    print("vertex_evaluations:", n_vertices)
    print("zero_face_tests:", n_zero)
    print("LIMIT: supplied vertices and candidate enumeration are not independently regenerated.")

if __name__ == "__main__":
    main()
