#!/usr/bin/env python3
"""Independent replay of the six-machine 23M certificate classes and core memberships.

Run from the archive root:
  python verification/inspect_6m_core.py

The script checks the compressed archive against the committed manifest, then
recomputes the 23M certificate partition and the GLOBAL_23M/dom_strict
configuration memberships. It does not depend on the historical inspector.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

ARCHIVE_SHA256 = "a8a11cdc393abfa684c52bbf34f60c5b0dbacb5210eaf2276eb26f6c4cf35dfb"
ARCHIVE_BYTES = 1_674_131


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, default=Path("certificates_6m.jsonl.gz"))
    parser.add_argument("--manifest", type=Path, default=Path("manifest_6m.json"))
    parser.add_argument("--output", type=Path, default=Path("verification/six_machine_core_memberships.json"))
    args = parser.parse_args()

    raw = args.archive.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if len(raw) != ARCHIVE_BYTES or digest != ARCHIVE_SHA256:
        raise SystemExit(f"archive integrity FAIL: bytes={len(raw)} sha256={digest}")

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    expected = manifest["files"]["certificates_6m.jsonl.gz"]
    if expected["bytes"] != len(raw) or expected["sha256"] != digest:
        raise SystemExit("archive does not match manifest")

    rows = []
    with gzip.open(args.archive, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if line.strip():
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    raise SystemExit(f"invalid JSONL at line {line_number}: {exc}") from exc

    classes = Counter()
    global_ids: set[int] = set()
    dom_strict_ids: set[int] = set()
    global_multiplicity = Counter()
    global_signature_support = 0
    global_signature_exact_set = 0
    level23m = 0
    term2 = 0
    dom_term2 = 0

    for row in rows:
        config_idx = row["config_idx"]
        for cert in row.get("certs", []):
            if cert.get("level") != "23M":
                continue
            level23m += 1
            names = [term[1] for term in cert["terms"]]
            strict = any("dom_strict" in name for name in names)

            if strict:
                classes["dom_strict"] += 1
                dom_strict_ids.add(config_idx)
                if len(names) == 2:
                    dom_term2 += 1
            elif len(names) == 2:
                classes["trivial_2term_non_strict"] += 1
            else:
                classes["nontrivial_non_strict"] += 1

            if len(names) == 2:
                term2 += 1

            if cert.get("scope") == "GLOBAL":
                global_ids.add(config_idx)
                global_multiplicity[config_idx] += 1
                name_set = set(names)
                if {"move2_single", "move3_single", "pos"} <= name_set:
                    global_signature_support += 1
                if name_set == {"move2_single", "move3_single", "pos"}:
                    global_signature_exact_set += 1

    intersection = sorted(global_ids & dom_strict_ids)
    global_only = sorted(global_ids - dom_strict_ids)
    dom_strict_only = sorted(dom_strict_ids - global_ids)
    union = sorted(global_ids | dom_strict_ids)
    class_sum = sum(classes.values())

    checks = {
        "line_count": len(rows) == 20_948,
        "level23m_count": level23m == 4_302,
        "trivial_2term_non_strict": classes["trivial_2term_non_strict"] == 2_445,
        "nontrivial_non_strict": classes["nontrivial_non_strict"] == 1_305,
        "dom_strict_certificates": classes["dom_strict"] == 552,
        "classes_partition_4302": class_sum == level23m == 4_302,
        "global23m_count": len(global_ids) == 179 and sum(global_multiplicity.values()) == 179,
        "one_global23m_record_per_config": all(v == 1 for v in global_multiplicity.values()),
        "dom_strict_config_count": len(dom_strict_ids) == 169,
        "intersection_count": len(intersection) == 77,
        "union_count": len(union) == 271,
    }
    if not all(checks.values()):
        raise SystemExit("classification replay FAIL: " + json.dumps(checks, sort_keys=True))

    result = {
        "schema": "six-machine-core-membership-replay/1",
        "source": {
            "archive": str(args.archive),
            "archive_bytes": len(raw),
            "archive_sha256": digest,
            "jsonl_records": len(rows),
        },
        "definitions": {
            "level": "Only certificate objects with level == 23M are included.",
            "dom_strict": "A certificate contains at least one term name containing 'dom_strict'.",
            "trivial_2term_non_strict": "Exactly two terms and no dom_strict term.",
            "nontrivial_non_strict": "No dom_strict term and not exactly two terms.",
            "global_23m": "scope == GLOBAL and level == 23M; this is an orthogonal scope membership, not a fourth disjoint certificate class.",
            "configuration_membership": "A config_idx belongs if at least one level-23M certificate in that row meets the class rule.",
        },
        "counts": {
            "level23m_certificate_occurrences": level23m,
            "trivial_2term_non_strict": classes["trivial_2term_non_strict"],
            "nontrivial_non_strict": classes["nontrivial_non_strict"],
            "dom_strict": classes["dom_strict"],
            "two_term_certificates": term2,
            "two_term_dom_strict": dom_term2,
            "global_23m_distinct_configs": len(global_ids),
            "dom_strict_distinct_configs": len(dom_strict_ids),
            "intersection": len(intersection),
            "global_only": len(global_only),
            "dom_strict_only": len(dom_strict_only),
            "union": len(union),
            "global_signature_contains_all_three_labels": global_signature_support,
            "global_signature_exactly_three_distinct_labels": global_signature_exact_set,
        },
        "partition": {
            "classes": ["trivial_2term_non_strict", "nontrivial_non_strict", "dom_strict"],
            "sum": class_sum,
            "equals_level23m_total": class_sum == level23m,
        },
        "memberships": {
            "global_23m": sorted(global_ids),
            "dom_strict": sorted(dom_strict_ids),
            "intersection": intersection,
            "global_only": global_only,
            "dom_strict_only": dom_strict_only,
            "union": union,
        },
        "checks": checks,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print("PASS: 23M certificate-class partition and configuration memberships")
    print(json.dumps({"counts": result["counts"], "checks": checks}, indent=2, sort_keys=True))
    print(f"report: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
