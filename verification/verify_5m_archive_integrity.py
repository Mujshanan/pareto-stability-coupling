#!/usr/bin/env python3
"""Independent stdlib-only integrity and exact-identity verifier for the 5M archive.

Checks the canonical manifest/archive bijection and every stored Motzkin
linear identity in exact integer arithmetic. It does NOT independently prove
that every metadata tag is a semantically valid inequality for the model;
that is a separate semantic-verification obligation.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import re
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path

STATES = tuple((r, s) for r in range(6) for s in range(r, 6))
CONFIG_COUNT = 53130
EXPECTED_TYPES = {
    "UNCOND_2": 39371,
    "LEMMA1_2": 5421,
    "UNIV_3": 2636,
    "NO_OPPOSING_MARGINAL": 1436,
    "MOTZKIN": 4266,
}
EXPECTED_BRANCHES = {"S1": 1116, "S2A": 3092, "S2B": 246, "S3": 11}
EXPECTED_PROOFS = {"S1": 1116, "S2A": 25732, "S2B": 2392, "S3": 163}
WEAK_KINDS = {"move_single", "move_coupled_weak", "lemma1", "move_equal", "order"}
STRICT_KINDS = {"triple_opt", "pos", "move_dom_strict", "move_coupled_strict"}
EXPECTED_MANIFEST_SHA256 = "eca129e3820dfd4253968e2b66cce10749135000b19ddfefcac97125866ad7a7"
EXPECTED_ARCHIVE_SHA256 = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_multiset(text: str):
    values = [int(x) for x in re.findall(r"\d+", text)]
    if len(values) != 10:
        raise ValueError(f"Malformed manifest multiset: {text!r}")
    states = tuple((values[i], values[i + 1]) for i in range(0, 10, 2))
    if any(not (0 <= r <= s <= 5) for r, s in states):
        raise ValueError(f"Invalid machine state in manifest multiset: {states!r}")
    if tuple(sorted(states)) != states:
        raise ValueError(f"Noncanonical manifest multiset: {states!r}")
    return states


def iter_proofs(branch):
    if "proof" in branch:
        yield branch["proof"]
        return
    if "proofs" in branch:
        for item in branch["proofs"]:
            yield item["proof"]
        return
    found = False
    for key in ("proofs_2a", "proofs_2b", "proofs_3"):
        for item in branch.get(key, []):
            found = True
            yield item["proof"]
    if not found:
        raise ValueError(f"Branch has no proof payload: {branch.keys()!r}")


def verify_proof(proof, context):
    if not isinstance(proof, dict) or set(proof) != {"A", "B"}:
        raise ValueError(f"Malformed Motzkin proof in {context}")
    A, B = proof["A"], proof["B"]
    if not isinstance(A, list) or not isinstance(B, list) or not B:
        raise ValueError(f"Missing strict side B in {context}")
    total = [0] * 5
    strict_seen = False
    support = 0
    max_coeff = 0
    for side_name, rows in (("A", A), ("B", B)):
        for item in rows:
            if not isinstance(item, dict):
                raise ValueError(f"Malformed row record in {context}")
            row, coeff, meta = item.get("row"), item.get("coeff"), item.get("meta")
            if not isinstance(row, list) or len(row) != 5 or not all(
                isinstance(x, int) and not isinstance(x, bool) for x in row
            ):
                raise ValueError(f"Malformed five-vector in {context}: {row!r}")
            if not isinstance(coeff, int) or isinstance(coeff, bool) or coeff <= 0:
                raise ValueError(f"Nonpositive/noninteger Motzkin coefficient in {context}: {coeff!r}")
            if not isinstance(meta, dict) or not isinstance(meta.get("kind"), str):
                raise ValueError(f"Missing row metadata in {context}")
            kind = meta["kind"]
            allowed = WEAK_KINDS if side_name == "A" else STRICT_KINDS
            if kind not in allowed:
                raise ValueError(f"Unexpected {side_name}-side row kind {kind!r} in {context}")
            if side_name == "B":
                strict_seen = True
            for j, value in enumerate(row):
                total[j] += coeff * value
            support += int(any(row))
            max_coeff = max(max_coeff, coeff)
    if not strict_seen:
        raise ValueError(f"No strict-side row in {context}")
    if total != [0] * 5:
        raise ValueError(f"Nonzero exact Motzkin identity in {context}: {total}")
    return support, max_coeff


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("manifest_5m.csv"))
    parser.add_argument("--archive", type=Path, default=Path("certificates_5m.jsonl.gz"))
    args = parser.parse_args()

    print("1/3 Checking exact source hashes and rebuilding canonical universe...", flush=True)
    if sha256(args.manifest) != EXPECTED_MANIFEST_SHA256:
        raise ValueError("Manifest SHA-256 mismatch; expected the committed LF-normalized source")
    if sha256(args.archive) != EXPECTED_ARCHIVE_SHA256:
        raise ValueError("Certificate archive SHA-256 mismatch")
    universe = [
        tuple(STATES[i] for i in indices)
        for indices in combinations_with_replacement(range(len(STATES)), 5)
    ]
    if len(universe) != CONFIG_COUNT:
        raise ValueError(f"Unexpected universe size: {len(universe)}")
    with args.manifest.open(newline="", encoding="utf-8") as stream:
        manifest = list(csv.DictReader(stream))
    if len(manifest) != CONFIG_COUNT:
        raise ValueError(f"Manifest row count {len(manifest)} != {CONFIG_COUNT}")
    if set(manifest[0]) != {"index", "multiset", "cert_type"}:
        raise ValueError(f"Unexpected manifest columns: {manifest[0].keys()!r}")
    manifest_by_index = {}
    type_counts = Counter()
    for row in manifest:
        idx = int(row["index"])
        if not 0 <= idx < CONFIG_COUNT or idx in manifest_by_index:
            raise ValueError(f"Invalid or duplicate manifest index: {idx}")
        if parse_multiset(row["multiset"]) != universe[idx]:
            raise ValueError(f"Manifest index-to-multiset mismatch at {idx}")
        if row["cert_type"] not in EXPECTED_TYPES:
            raise ValueError(f"Unknown manifest category at {idx}: {row['cert_type']!r}")
        manifest_by_index[idx] = row
        type_counts[row["cert_type"]] += 1
    if set(manifest_by_index) != set(range(CONFIG_COUNT)) or dict(type_counts) != EXPECTED_TYPES:
        raise ValueError(f"Manifest partition mismatch: {dict(type_counts)}")
    print(f"    PASS: {CONFIG_COUNT:,} canonical configurations; {dict(type_counts)}", flush=True)

    print("2/3 Checking archive bijection and all Motzkin identities...", flush=True)
    seen = set()
    archive_types = Counter()
    branches = Counter()
    proofs = Counter()
    total_proofs = 0
    global_max_support = 0
    global_max_coeff = 0
    with gzip.open(args.archive, "rt", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            rec = json.loads(line)
            idx = rec.get("idx")
            if not isinstance(idx, int) or isinstance(idx, bool) or not 0 <= idx < CONFIG_COUNT:
                raise ValueError(f"Invalid archive index at line {line_no}: {idx!r}")
            if idx in seen:
                raise ValueError(f"Duplicate archive index: {idx}")
            seen.add(idx)
            ms = tuple(tuple(state) for state in rec.get("ms", []))
            if ms != universe[idx]:
                raise ValueError(f"Archive index-to-multiset mismatch at index {idx}")
            category = rec.get("type")
            if category != manifest_by_index[idx]["cert_type"]:
                raise ValueError(f"Manifest/archive category mismatch at index {idx}")
            archive_types[category] += 1
            if category == "MOTZKIN":
                for branch_no, branch in enumerate(rec.get("branches", []), 1):
                    stage = branch.get("stage")
                    if stage not in EXPECTED_BRANCHES:
                        raise ValueError(f"Unknown branch stage at index {idx}: {stage!r}")
                    branches[stage] += 1
                    for proof_no, proof in enumerate(iter_proofs(branch), 1):
                        support, coeff = verify_proof(
                            proof, f"idx={idx}, stage={stage}, branch={branch_no}, proof={proof_no}"
                        )
                        proofs[stage] += 1
                        total_proofs += 1
                        global_max_support = max(global_max_support, support)
                        global_max_coeff = max(global_max_coeff, coeff)
    if seen != set(range(CONFIG_COUNT)):
        missing = sorted(set(range(CONFIG_COUNT)) - seen)
        raise ValueError(f"Archive partition incomplete; first missing indices: {missing[:10]}")
    if dict(archive_types) != EXPECTED_TYPES:
        raise ValueError(f"Archive category counts mismatch: {dict(archive_types)}")
    if dict(branches) != EXPECTED_BRANCHES:
        raise ValueError(f"Branch counts mismatch: {dict(branches)}")
    if dict(proofs) != EXPECTED_PROOFS or total_proofs != 29403:
        raise ValueError(f"Proof-object count mismatch: {dict(proofs)} / {total_proofs}")
    if global_max_support != 6 or global_max_coeff != 1293:
        raise ValueError(f"Unexpected max support/coefficient: {global_max_support}, {global_max_coeff}")
    print(f"    PASS: {total_proofs:,} exact Motzkin identities; branches={dict(branches)}", flush=True)
    print(f"    PASS: max support={global_max_support}, max coefficient={global_max_coeff}", flush=True)

    print("3/3 Hashing exact input files...", flush=True)
    print(f"    {args.manifest.name}: {args.manifest.stat().st_size} bytes SHA256={sha256(args.manifest)}")
    print(f"    {args.archive.name}: {args.archive.stat().st_size} bytes SHA256={sha256(args.archive)}")
    print("=== PASS: archive partition and stored Motzkin identities verified ===")
    print("TRUST BOUNDARY: this script checks manifest correspondence and exact row identities; it does not independently prove semantic validity of every tagged inequality or soundness of the full generator/search procedure.")


if __name__ == "__main__":
    main()
