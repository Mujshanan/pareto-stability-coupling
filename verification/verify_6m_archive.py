#!/usr/bin/env python3
"""
Independent stdlib-only exact Fraction verifier for the Six-Machine Theorem Archive.

This verifier shares no code with the archive generator, audit, or exporter.

Checks:
  1. File SHA-256 hashes and byte sizes against manifest_6m.json.
  2. Exact partition of all 230,230 unordered six-machine configurations.
  3. All 206,479 filter-eliminated forced-order two-machine witnesses.
  4. All 3,589 zero-canonical-OPT[M] configurations.
  5. OPT[M] weak-majorization exhaustiveness for M = 0,...,15.
  6. All integer Motzkin certificates in exact Fraction arithmetic and coverage
     of all 949,673 expanded Lemma-1-compatible OPT[M] pairs.
  7. Built-in negative tests for a mutated coefficient, support vector, and row tag.

The verifier intentionally does not infer the mathematical meaning of an
unrecognized archive field. Unknown certificate levels, scopes, tags, or
malformed records fail closed.
"""
from __future__ import annotations

import copy
import csv
import gzip
import hashlib
import json
import sys
import time
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path

H = (0, 0, 3, 4, 6, 7)
STATES = tuple((r, s) for r in range(6) for s in range(r, 6))
STRICT_TAGS = frozenset(("pos", "move2_dom_strict", "move3_dom_strict", "alpha", "beta"))
CONFIG_COUNT = 230230
FILTER_COUNT = 206479
ZERO_COUNT = 3589
EXPANDED_PAIR_COUNT = 949673


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def valid_state(r: int, s: int) -> bool:
    return isinstance(r, int) and not isinstance(r, bool) and isinstance(s, int) and not isinstance(s, bool) and 0 <= r <= s <= 5


def validate_config_record(cidx, ms, source: str) -> None:
    if not isinstance(cidx, int) or isinstance(cidx, bool) or not 0 <= cidx < CONFIG_COUNT:
        raise ValueError(f"{source}: invalid config_idx {cidx!r}")
    if not isinstance(ms, tuple) or len(ms) != 6:
        raise ValueError(f"{source}: expected exactly six machine states")
    if not all(isinstance(state, tuple) and len(state) == 2 and valid_state(*state) for state in ms):
        raise ValueError(f"{source}: invalid machine state in {ms!r}")
    if tuple(sorted(ms)) != ms:
        raise ValueError(f"{source}: machine multiset is not in canonical state order")


def build_opt_sets():
    opt = {}
    checked = 0
    for M in range(16):
        vecs = sorted({
            tuple(sorted((a, b, c), reverse=True))
            for a in range(6) for b in range(6) for c in range(6)
            if a + b + c == M
        })
        kept = []
        for v in vecs:
            pv = (H[v[0]], H[v[0]] + H[v[1]], H[v[0]] + H[v[1]] + H[v[2]])
            dom = False
            for u in vecs:
                if u == v:
                    continue
                pu = (H[u[0]], H[u[0]] + H[u[1]], H[u[0]] + H[u[1]] + H[u[2]])
                if pu[0] >= pv[0] and pu[1] >= pv[1] and pu[2] >= pv[2] and pu != pv:
                    dom = True
                    break
            if not dom:
                kept.append(v)
        opt[M] = kept
        for v in vecs:
            pv = (H[v[0]], H[v[0]] + H[v[1]], H[v[0]] + H[v[1]] + H[v[2]])
            if not any(
                H[u[0]] >= pv[0]
                and H[u[0]] + H[u[1]] >= pv[1]
                and H[u[0]] + H[u[1]] + H[u[2]] >= pv[2]
                for u in kept
            ):
                raise ValueError(f"OPT[{M}] fails weak majorization on {v}")
            checked += 1
    return opt, checked


def build_rs_tables():
    by2 = defaultdict(set)
    for a in STATES:
        for b in STATES:
            by2[(a[0] + b[0], a[1] + b[1])].add(
                (H[a[0]], H[b[0]], H[a[1]], H[b[1]])
            )
    by3 = defaultdict(set)
    for a in STATES:
        for b in STATES:
            for c in STATES:
                by3[(a[0] + b[0] + c[0], a[1] + b[1] + c[1])].add(
                    (H[a[0]], H[b[0]], H[c[0]], H[a[1]], H[b[1]], H[c[1]])
                )
    return {k: tuple(v) for k, v in by2.items()}, {k: tuple(v) for k, v in by3.items()}


def compat_orders(ms, triple):
    h0 = [H[ms[i][0]] for i in triple]
    h1 = [H[ms[i][1]] for i in triple]
    out = []
    for p in permutations(range(3)):
        ok = True
        for u in range(3):
            for v in range(u + 1, 3):
                a, b = p[u], p[v]
                if h0[b] >= h0[a] and h1[b] >= h1[a] and (h0[b] > h0[a] or h1[b] > h1[a]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(tuple(triple[k] for k in p))
    return out


def expanded_opt_pairs(ms, opt):
    pairs = set()
    idx = (0, 1, 2, 3, 4, 5)
    for A in combinations(idx, 3):
        B = tuple(i for i in idx if i not in A)
        rA = sum(ms[i][0] for i in A)
        sB = sum(ms[i][1] for i in B)
        als = set()
        for Ao in compat_orders(ms, A):
            for u in opt[rA]:
                v = [0] * 6
                for p, q in enumerate(Ao):
                    v[q] = H[u[p]] - H[ms[q][0]]
                if any(v):
                    acc = 0
                    for q in Ao:
                        acc += v[q]
                        if acc > 0:
                            als.add(tuple(v))
                            break
        if not als:
            continue
        bes = set()
        for Bo in compat_orders(ms, B):
            for u in opt[sB]:
                v = [0] * 6
                for p, q in enumerate(Bo):
                    v[q] = H[u[p]] - H[ms[q][1]]
                if any(v):
                    acc = 0
                    for q in Bo:
                        acc += v[q]
                        if acc > 0:
                            bes.add(tuple(v))
                            break
        for al in als:
            for be in bes:
                pairs.add((al, be))
    return pairs


def canon_opt_pairs_nonempty(ms, opt):
    idx = (0, 1, 2, 3, 4, 5)
    for A in combinations(idx, 3):
        B = tuple(i for i in idx if i not in A)
        rA = sum(ms[i][0] for i in A)
        sB = sum(ms[i][1] for i in B)
        Ao = sorted(A, key=lambda i: (-H[ms[i][0]], -H[ms[i][1]], i))
        Bo = sorted(B, key=lambda i: (-H[ms[i][1]], -H[ms[i][0]], i))
        has_a = False
        for u in opt[rA]:
            v = [0] * 6
            for p, q in enumerate(Ao):
                v[q] = H[u[p]] - H[ms[q][0]]
            if any(v):
                acc = 0
                for q in Ao:
                    acc += v[q]
                    if acc > 0:
                        has_a = True
                        break
            if has_a:
                break
        if not has_a:
            continue
        for u in opt[sB]:
            v = [0] * 6
            for p, q in enumerate(Bo):
                v[q] = H[u[p]] - H[ms[q][1]]
            if any(v):
                acc = 0
                for q in Bo:
                    acc += v[q]
                    if acc > 0:
                        return True
    return False


def build_valid_premise_tags(ms, by2, by3, include_3m: bool):
    """Independently map every valid (tag, vector) premise for this configuration."""
    valid = set()
    h0 = [H[x[0]] for x in ms]
    h1 = [H[x[1]] for x in ms]
    for i in range(6):
        valid.add(("pos", tuple(1 if k == i else 0 for k in range(6))))
    for i in range(6):
        for j in range(6):
            if i != j and (h0[i] > h0[j] or h1[i] > h1[j]):
                r = [0] * 6
                r[i] = 1
                r[j] = -1
                valid.add(("lemma1", tuple(r)))
    for i, j in combinations(range(6), 2):
        rs = (ms[i][0] + ms[j][0], ms[i][1] + ms[j][1])
        for h0a, h0b, h1a, h1b in by2[rs]:
            d0 = [0] * 6
            d1 = [0] * 6
            d0[i] = h0a - h0[i]
            d0[j] = h0b - h0[j]
            d1[i] = h1a - h1[i]
            d1[j] = h1b - h1[j]
            if not any(d0) and any(d1):
                valid.add(("move2_single", tuple(-x for x in d1)))
            elif not any(d1) and any(d0):
                valid.add(("move2_single", tuple(-x for x in d0)))
            elif d0 == d1 and any(d0):
                valid.add(("move2_equal", tuple(-x for x in d0)))
            elif include_3m and any(d0) and any(d1):
                if all(d1[u] >= d0[u] for u in range(6)) and any(d1[u] > d0[u] for u in range(6)):
                    valid.add(("move2_dom_strict", tuple(-x for x in d0)))
                elif all(d0[u] >= d1[u] for u in range(6)) and any(d0[u] > d1[u] for u in range(6)):
                    valid.add(("move2_dom_strict", tuple(-x for x in d1)))
    if include_3m:
        for i, j, k in combinations(range(6), 3):
            rs = (ms[i][0] + ms[j][0] + ms[k][0], ms[i][1] + ms[j][1] + ms[k][1])
            for h0a, h0b, h0c, h1a, h1b, h1c in by3[rs]:
                d0 = [0] * 6
                d1 = [0] * 6
                d0[i] = h0a - h0[i]
                d0[j] = h0b - h0[j]
                d0[k] = h0c - h0[k]
                d1[i] = h1a - h1[i]
                d1[j] = h1b - h1[j]
                d1[k] = h1c - h1[k]
                if not any(d0) and any(d1):
                    valid.add(("move3_single", tuple(-x for x in d1)))
                elif not any(d1) and any(d0):
                    valid.add(("move3_single", tuple(-x for x in d0)))
                elif d0 == d1 and any(d0):
                    valid.add(("move3_equal", tuple(-x for x in d0)))
                elif any(d0) and any(d1):
                    if all(d1[u] >= d0[u] for u in range(6)) and any(d1[u] > d0[u] for u in range(6)):
                        valid.add(("move3_dom_strict", tuple(-x for x in d0)))
                    elif all(d0[u] >= d1[u] for u in range(6)) and any(d0[u] > d1[u] for u in range(6)):
                        valid.add(("move3_dom_strict", tuple(-x for x in d1)))
    return valid


def verify_single_cert(cert_obj, valid_2m, valid_23m):
    scope = cert_obj.get("scope")
    level = cert_obj.get("level")
    target = cert_obj.get("target")
    terms = cert_obj.get("terms")
    if level not in ("2M", "23M"):
        raise ValueError(f"Unknown certificate level: {level!r}")
    if scope not in ("GLOBAL", "AL", "BE", "PAIR"):
        raise ValueError(f"Unknown certificate scope: {scope!r}")
    if not isinstance(terms, list) or not terms:
        raise ValueError("Empty or malformed certificate terms")
    if scope in ("AL", "BE", "PAIR") and not isinstance(target, list):
        raise ValueError("Malformed scoped certificate target")

    valid_prem = valid_2m if level == "2M" else valid_23m
    allowed_extra = set()
    if scope == "AL":
        if len(target) != 6:
            raise ValueError("AL target must have six coordinates")
        allowed_extra.add(("alpha", tuple(target)))
    elif scope == "BE":
        if len(target) != 6:
            raise ValueError("BE target must have six coordinates")
        allowed_extra.add(("beta", tuple(target)))
    elif scope == "PAIR":
        if (
            len(target) != 2
            or not all(isinstance(v, list) and len(v) == 6 for v in target)
        ):
            raise ValueError("PAIR target must contain two six-coordinate vectors")
        allowed_extra.add(("alpha", tuple(target[0])))
        allowed_extra.add(("beta", tuple(target[1])))

    acc = [Fraction(0)] * 6
    has_strict = False
    for term in terms:
        if not isinstance(term, list) or len(term) != 3:
            raise ValueError(f"Malformed certificate term: {term!r}")
        coeff, tag, vec = term
        if not isinstance(coeff, int) or isinstance(coeff, bool) or coeff <= 0:
            raise ValueError(f"Invalid coefficient: {coeff!r}")
        if not isinstance(tag, str):
            raise ValueError(f"Invalid premise tag: {tag!r}")
        if not isinstance(vec, list) or len(vec) != 6 or not all(
            isinstance(x, int) and not isinstance(x, bool) for x in vec
        ):
            raise ValueError(f"Invalid vector: {vec!r}")
        tv = (tag, tuple(vec))
        if tv not in valid_prem and tv not in allowed_extra:
            raise ValueError(f"Invalid (tag, vector) for level={level}, scope={scope}: {tv}")
        if tag in STRICT_TAGS:
            has_strict = True
        fc = Fraction(coeff)
        for k in range(6):
            acc[k] += fc * vec[k]
    if not has_strict:
        raise ValueError("Certificate has no strict inequality term")
    if any(x != 0 for x in acc):
        raise ValueError(f"Certificate linear combination is nonzero: {acc}")


def run_negative_tests(sample_rec, by2, by3):
    if not sample_rec or not sample_rec.get("certs"):
        raise ValueError("No sample certificate available for negative tests")
    ms = tuple(tuple(x) for x in sample_rec["ms"])
    validate_config_record(sample_rec["config_idx"], ms, "negative-test sample")
    v2 = build_valid_premise_tags(ms, by2, by3, False)
    v23 = build_valid_premise_tags(ms, by2, by3, True)
    cert = sample_rec["certs"][0]
    verify_single_cert(cert, v2, v23)

    bad1 = copy.deepcopy(cert)
    bad1["terms"][0][0] += 1
    try:
        verify_single_cert(bad1, v2, v23)
        raise RuntimeError("NEGATIVE TEST FAILED: mutated coefficient was accepted")
    except ValueError:
        pass

    bad2 = copy.deepcopy(cert)
    bad2["terms"][0][2][0] += 1
    try:
        verify_single_cert(bad2, v2, v23)
        raise RuntimeError("NEGATIVE TEST FAILED: mutated support vector was accepted")
    except ValueError:
        pass

    bad3 = copy.deepcopy(cert)
    orig_tag = bad3["terms"][0][1]
    bad3["terms"][0][1] = "pos" if orig_tag != "pos" else "lemma1"
    try:
        verify_single_cert(bad3, v2, v23)
        raise RuntimeError("NEGATIVE TEST FAILED: mutated row tag was accepted")
    except ValueError:
        pass
    return 3


def main():
    t0 = time.time()
    archive_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    manifest_path = archive_dir / "manifest_6m.json"
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    print("1/6 Verifying SHA-256 hashes and byte sizes...", flush=True)
    for fname, meta in manifest["files"].items():
        p = archive_dir / fname
        actual_sz = p.stat().st_size
        actual_sha = sha256_file(p)
        assert actual_sz == meta["bytes"], f"Size mismatch for {fname}: {actual_sz} != {meta['bytes']}"
        assert actual_sha == meta["sha256"], f"SHA-256 mismatch for {fname}"
    print("    OK (all hashes match).", flush=True)

    print("2/6 Rebuilding & verifying OPT[M] weak majorization (M=0..15)...", flush=True)
    opt, opt_checked = build_opt_sets()
    assert opt_checked == manifest["opt_generator_verification"]["nonincreasing_triples_checked"]
    for M in range(16):
        assert [list(u) for u in opt[M]] == manifest["opt_generator_verification"]["opt_sets"][str(M)]
    by2, by3 = build_rs_tables()
    print(f"    OK ({opt_checked} triples checked).", flush=True)

    print("3/6 Verifying all filter-eliminated forced-order witnesses...", flush=True)
    seen_indices = set()
    filter_indices = set()
    n_filt = 0
    with gzip.open(archive_dir / "filter_eliminated_6m.csv.gz", "rt", encoding="utf-8") as gf:
        r = csv.DictReader(gf)
        required = {
            "config_idx", "ms", "i", "j", "c_r", "c_s", "d_r", "d_s",
            "d0a", "d0b", "d1a", "d1b",
        }
        if not required.issubset(set(r.fieldnames or [])):
            raise ValueError(f"Filter CSV missing columns: {sorted(required - set(r.fieldnames or []))}")
        for row in r:
            cidx = int(row["config_idx"])
            ms = tuple(tuple(map(int, tok.split(","))) for tok in row["ms"].split(";"))
            validate_config_record(cidx, ms, "filter row")
            if cidx in seen_indices:
                raise ValueError(f"Duplicate or overlapping config_idx in filter archive: {cidx}")
            seen_indices.add(cidx)
            filter_indices.add(cidx)

            i, j = int(row["i"]), int(row["j"])
            c = (int(row["c_r"]), int(row["c_s"]))
            d = (int(row["d_r"]), int(row["d_s"]))
            d0a, d0b = int(row["d0a"]), int(row["d0b"])
            d1a, d1b = int(row["d1a"]), int(row["d1b"])
            assert 0 <= i < j < 6
            assert valid_state(*c) and valid_state(*d)
            a, b = ms[i], ms[j]
            assert c[0] + d[0] == a[0] + b[0] and c[1] + d[1] == a[1] + b[1]
            assert d0a == H[c[0]] - H[a[0]] and d0b == H[d[0]] - H[b[0]]
            assert d1a == H[c[1]] - H[a[1]] and d1b == H[d[1]] - H[b[1]]
            assert d0a + d0b >= 0 and d1a + d1b >= 0
            assert d0a + d0b > 0 or d1a + d1b > 0
            ra, sa, rb, sb = H[a[0]], H[a[1]], H[b[0]], H[b[1]]
            agb = (ra > rb) or (sa > sb)
            bga = (rb > ra) or (sb > sa)
            ok = (
                (agb and bga)
                or (agb and not bga and d0a >= 0 and d1a >= 0)
                or (bga and not agb and d0b >= 0 and d1b >= 0)
                or (not agb and not bga and d0a >= 0 and d0b >= 0 and d1a >= 0 and d1b >= 0)
            )
            assert ok, f"Invalid filter witness at config_idx={cidx}"
            n_filt += 1
    assert n_filt == FILTER_COUNT
    assert len(filter_indices) == FILTER_COUNT
    print(f"    OK ({n_filt:,} distinct witnesses verified, {time.time()-t0:.1f}s).", flush=True)

    print("4/6 Verifying Motzkin certificates & expanded pair coverage...", flush=True)
    cert_configs = {}
    cert_indices = set()
    n_certs = 0
    n_pairs = 0
    sample_rec = None
    with gzip.open(archive_dir / "certificates_6m.jsonl.gz", "rt", encoding="utf-8") as cf:
        for line in cf:
            rec = json.loads(line)
            if sample_rec is None:
                sample_rec = rec
            cidx = rec["config_idx"]
            ms = tuple(tuple(x) for x in rec["ms"])
            validate_config_record(cidx, ms, "certificate record")
            if cidx in seen_indices:
                raise ValueError(f"Duplicate or overlapping certificate config_idx: {cidx}")
            seen_indices.add(cidx)
            cert_indices.add(cidx)
            cert_configs[cidx] = (rec["was_zero_canon"], rec["n_expanded_pairs"], ms)

            need_3m = any(c.get("level") == "23M" for c in rec["certs"])
            v2 = build_valid_premise_tags(ms, by2, by3, False)
            v23 = build_valid_premise_tags(ms, by2, by3, True) if need_3m else set()

            has_global = False
            cov_al = set()
            cov_be = set()
            cov_pair = set()
            for cobj in rec["certs"]:
                verify_single_cert(cobj, v2, v23)
                n_certs += 1
                sc = cobj["scope"]
                if sc == "GLOBAL":
                    has_global = True
                elif sc == "AL":
                    cov_al.add(tuple(cobj["target"]))
                elif sc == "BE":
                    cov_be.add(tuple(cobj["target"]))
                elif sc == "PAIR":
                    cov_pair.add((tuple(cobj["target"][0]), tuple(cobj["target"][1])))

            exp_p = expanded_opt_pairs(ms, opt)
            assert len(exp_p) == rec["n_expanded_pairs"]
            if not has_global:
                for al, be in exp_p:
                    if al not in cov_al and be not in cov_be and (al, be) not in cov_pair:
                        raise AssertionError(f"Uncovered pair for config_idx={cidx}")
            n_pairs += len(exp_p)
    assert n_certs == manifest["counts"]["total_certificates_stored"]
    assert n_pairs == EXPANDED_PAIR_COUNT
    expected_cert_configs = manifest["counts"].get("certificate_configs")
    if expected_cert_configs is not None:
        assert len(cert_indices) == expected_cert_configs
    print(f"    OK ({n_certs:,} certificates, {n_pairs:,} expanded pairs fully covered, {time.time()-t0:.1f}s).", flush=True)

    print("5/6 Verifying all zero-canonical-OPT[M] configurations...", flush=True)
    n_true = 0
    n_neg = 0
    n_xref = 0
    zero_indices = set()
    zero_xref_indices = set()
    with gzip.open(archive_dir / "zero_opt_6m.jsonl.gz", "rt", encoding="utf-8") as zf:
        for line in zf:
            rec = json.loads(line)
            cidx = rec["config_idx"]
            ms = tuple(tuple(x) for x in rec["ms"])
            validate_config_record(cidx, ms, "zero-OPT record")
            if cidx in zero_indices:
                raise ValueError(f"Duplicate zero-OPT config_idx: {cidx}")
            zero_indices.add(cidx)
            cat = rec["category"]
            assert not canon_opt_pairs_nonempty(ms, opt), f"Expected empty canonical OPT at {cidx}"
            if cat == "HAS_EXPANDED_OPT":
                assert cidx in cert_configs and cert_configs[cidx][0] is True
                assert cert_configs[cidx][1] == rec["n_expanded_pairs"]
                assert cert_configs[cidx][2] == ms, f"Zero-OPT cross-reference multiset mismatch at {cidx}"
                n_xref += 1
                zero_xref_indices.add(cidx)
            else:
                if cidx in seen_indices:
                    raise ValueError(f"Unexpected duplicate/overlapping zero-OPT config_idx: {cidx}")
                seen_indices.add(cidx)
                assert len(expanded_opt_pairs(ms, opt)) == 0
                if cat == "TRUE_EMPTY":
                    for A in combinations(range(6), 3):
                        B = tuple(i for i in range(6) if i not in A)
                        rA, sA = sum(ms[i][0] for i in A), sum(ms[i][1] for i in A)
                        rB, sB = sum(ms[i][0] for i in B), sum(ms[i][1] for i in B)
                        ha = any(
                            any(v[p] - H[ms[A[p]][0]] != 0 for p in range(3))
                            for v in by3.get((rA, sA), ())
                        )
                        if ha:
                            hb = any(
                                any(v[p + 3] - H[ms[B[p]][1]] != 0 for p in range(3))
                                for v in by3.get((rB, sB), ())
                            )
                            assert not hb, f"TRUE_EMPTY violated at {cidx}"
                    n_true += 1
                elif cat == "NONZERO_ALL_NEG_PREFIX":
                    for A in combinations(range(6), 3):
                        B = tuple(i for i in range(6) if i not in A)
                        rA, sA = sum(ms[i][0] for i in A), sum(ms[i][1] for i in A)
                        rB, sB = sum(ms[i][0] for i in B), sum(ms[i][1] for i in B)
                        Aos = compat_orders(ms, A)
                        Bos = compat_orders(ms, B)
                        pos_a = False
                        for v in by3.get((rA, sA), ()):
                            d = {A[p]: v[p] - H[ms[A[p]][0]] for p in range(3)}
                            if any(d.values()):
                                for Ao in Aos:
                                    acc = 0
                                    if any((acc := acc + d[q]) > 0 for q in Ao):
                                        pos_a = True
                                        break
                            if pos_a:
                                break
                        if not pos_a:
                            continue
                        pos_b = False
                        for v in by3.get((rB, sB), ()):
                            d = {B[p]: v[p + 3] - H[ms[B[p]][1]] for p in range(3)}
                            if any(d.values()):
                                for Bo in Bos:
                                    acc = 0
                                    if any((acc := acc + d[q]) > 0 for q in Bo):
                                        pos_b = True
                                        break
                            if pos_b:
                                break
                        assert not pos_b, f"NONZERO_ALL_NEG_PREFIX violated at {cidx}"
                    n_neg += 1
                else:
                    raise ValueError(f"Unknown zero-OPT category {cat!r}")

    assert n_true == 979 and n_neg == 1824 and n_xref == 786
    assert len(cert_indices) == 20948
    expected_xref_indices = {i for i, (was_zero, _, _ms) in cert_configs.items() if was_zero}
    assert zero_xref_indices == expected_xref_indices
    assert len(zero_indices) == ZERO_COUNT
    assert len(seen_indices) == CONFIG_COUNT
    assert seen_indices == set(range(CONFIG_COUNT))
    print(f"    OK (979 TRUE_EMPTY, 1,824 NONZERO_ALL_NEG_PREFIX, 786 cross-references; full partition verified).", flush=True)

    print("6/6 Running deliberate negative corruption tests...", flush=True)
    n_negative_tests = run_negative_tests(sample_rec, by2, by3)
    assert n_negative_tests == 3
    print(f"    OK ({n_negative_tests}/3 deliberate corruptions rejected).", flush=True)

    dt = time.time() - t0
    print(f"\n=== VERIFICATION PASSED: 0 FAILURES ({dt:.2f}s) ===")


if __name__ == "__main__":
    main()
