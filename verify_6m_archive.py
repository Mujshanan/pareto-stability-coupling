"""
Independent stdlib-only exact Fraction verifier for the Six-Machine Theorem Archive.
(Hardened post-audit v2)

Shares ZERO code with the generator, audit, or exporter.
Checks:
  1. File SHA-256 hashes and byte sizes against manifest_6m.json.
  2. Exact canonical multiset universe reconstruction (230,230 configs) and
     strict index-to-multiset binding (ms == all_configs[config_idx]) on EVERY
     filter, certificate, and zero-OPT record, plus state validity.
  3. All 206,479 filter-eliminated forced-order 2-machine witnesses.
  4. OPT[M] weak-majorization exhaustiveness over M = 0..15.
  5. All 153,263 integer Motzkin certificates in exact Fraction arithmetic:
     - strict schema validation (level in {"2M", "23M"}, target shape & ints),
     - complete 2-machine premise reconstruction (including move2_dom_strict
       regardless of include_3m),
     - exact validation of every AL / BE / PAIR target against the config's
       independently generated candidate superset (sound Abel necessary condition:
       any prefix > 0 is a necessary condition for lambda . v > 0 under descending
       weights; NOT a sufficient condition, so refuting every member of this
       superset validly refutes every realizable opposing pair),
     - 100% coverage of all 949,673 expanded Lemma 1-compatible OPT[M] pairs.
  6. All 3,589 zero-canonical-OPT[M] configs:
     - 979 TRUE_EMPTY recomputed,
     - 1,824 NONZERO_ALL_NEG_PREFIX recomputed (all prefixes <= 0 => G <= 0 by Abel),
     - 786 HAS_EXPANDED_OPT cross-references verified for exact uniqueness and
       1-to-1 bijection with certificate records marked was_zero_canon == True.
  7. Built-in negative tests (mutated coefficient, mutated support vector,
     guaranteed-invalid row tag "__INVALID_TAG__", unknown level) confirming rejection.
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


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def valid_state(r: int, s: int) -> bool:
    return isinstance(r, int) and isinstance(s, int) and not isinstance(r, bool) and not isinstance(s, bool) and 0 <= r <= s <= 5


def validate_ms(ms, expected_ms, cidx: int):
    if len(ms) != 6:
        raise AssertionError(f"Expected 6 states at config_idx={cidx}, got {len(ms)}")
    for r, s in ms:
        if not valid_state(r, s):
            raise AssertionError(f"Invalid state {(r, s)} at config_idx={cidx}")
    if ms != expected_ms:
        raise AssertionError(f"Multiset mismatch at config_idx={cidx}: {ms} != {expected_ms}")


def build_opt_sets():
    opt = {}
    checked = 0
    for M in range(16):
        vecs = sorted({tuple(sorted((a, b, c), reverse=True))
                       for a in range(6) for b in range(6) for c in range(6) if a + b + c == M})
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
            if not any(H[u[0]] >= pv[0] and H[u[0]] + H[u[1]] >= pv[1] and H[u[0]] + H[u[1]] + H[u[2]] >= pv[2] for u in kept):
                raise ValueError(f"OPT[{M}] fails weak majorization on {v}")
            checked += 1
    return opt, checked


def build_rs_tables():
    by2 = defaultdict(set)
    for a in STATES:
        for b in STATES:
            by2[(a[0] + b[0], a[1] + b[1])].add((H[a[0]], H[b[0]], H[a[1]], H[b[1]]))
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


def has_necessary_positive_prefix(vec, order):
    """
    Sound NECESSARY condition (not sufficient) for sum_p lambda_{order[p]} * vec[order[p]] > 0
    under descending nonnegative weights lambda_{order[0]} >= lambda_{order[1]} >= lambda_{order[2]} > 0.
    By Abel summation:
        sum = (lam_1 - lam_2)*D_1 + (lam_2 - lam_3)*D_2 + lam_3*D_3.
    If all D_t <= 0 then sum <= 0. Contrapositively, sum > 0 implies exists t with D_t > 0.
    Thus filtering to {vec : exists t, D_t > 0} yields a sound SUPERSET of realizable gains.
    """
    acc = 0
    for q in order:
        acc += vec[q]
        if acc > 0:
            return True
    return False


def expanded_opt_candidate_sets(ms, opt):
    """Return (pairs, al_candidates, be_candidates) for ms over all Lemma 1-compatible orderings."""
    pairs = set()
    all_als = set()
    all_bes = set()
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
                if any(v) and has_necessary_positive_prefix(v, Ao):
                    als.add(tuple(v))
        if not als:
            continue
        bes = set()
        for Bo in compat_orders(ms, B):
            for u in opt[sB]:
                v = [0] * 6
                for p, q in enumerate(Bo):
                    v[q] = H[u[p]] - H[ms[q][1]]
                if any(v) and has_necessary_positive_prefix(v, Bo):
                    bes.add(tuple(v))
        if not bes:
            continue
        all_als.update(als)
        all_bes.update(bes)
        for al in als:
            for be in bes:
                pairs.add((al, be))
    return pairs, all_als, all_bes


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
            if any(v) and has_necessary_positive_prefix(v, Ao):
                has_a = True
                break
        if not has_a:
            continue
        for u in opt[sB]:
            v = [0] * 6
            for p, q in enumerate(Bo):
                v[q] = H[u[p]] - H[ms[q][1]]
            if any(v) and has_necessary_positive_prefix(v, Bo):
                return True
    return False


def build_valid_premise_tags(ms, by2, by3, include_3m: bool):
    """Independently map every valid (tag, vec) pair for ms. Always includes move2_dom_strict."""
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
            d0[i] = h0a - h0[i]; d0[j] = h0b - h0[j]
            d1[i] = h1a - h1[i]; d1[j] = h1b - h1[j]
            if not any(d0) and any(d1):
                valid.add(("move2_single", tuple(-x for x in d1)))
            elif not any(d1) and any(d0):
                valid.add(("move2_single", tuple(-x for x in d0)))
            elif d0 == d1 and any(d0):
                valid.add(("move2_equal", tuple(-x for x in d0)))
            elif any(d0) and any(d1):
                # 2-machine strict-dominance premise is valid independently of include_3m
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
                d0[i] = h0a - h0[i]; d0[j] = h0b - h0[j]; d0[k] = h0c - h0[k]
                d1[i] = h1a - h1[i]; d1[j] = h1b - h1[j]; d1[k] = h1c - h1[k]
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


def _is_int_vec6(x) -> bool:
    return isinstance(x, list) and len(x) == 6 and all(isinstance(v, int) and not isinstance(v, bool) for v in x)


def verify_single_cert(cert_obj, valid_2m, valid_23m, exp_als=None, exp_bes=None, exp_pairs=None):
    scope = cert_obj["scope"]
    level = cert_obj["level"]
    target = cert_obj["target"]
    terms = cert_obj["terms"]

    if level not in ("2M", "23M"):
        raise ValueError(f"Unknown certificate level: {level}")
    if not terms:
        raise ValueError("Empty certificate terms")

    valid_prem = valid_2m if level == "2M" else valid_23m
    allowed_extra = set()
    if scope == "GLOBAL":
        if target is not None:
            raise ValueError(f"GLOBAL target must be None, got {target}")
    elif scope == "AL":
        if not _is_int_vec6(target):
            raise ValueError(f"Invalid AL target shape: {target}")
        tv = tuple(target)
        if exp_als is not None and tv not in exp_als:
            raise ValueError(f"AL target not in independently generated candidate set: {tv}")
        allowed_extra.add(("alpha", tv))
    elif scope == "BE":
        if not _is_int_vec6(target):
            raise ValueError(f"Invalid BE target shape: {target}")
        tv = tuple(target)
        if exp_bes is not None and tv not in exp_bes:
            raise ValueError(f"BE target not in independently generated candidate set: {tv}")
        allowed_extra.add(("beta", tv))
    elif scope == "PAIR":
        if not (isinstance(target, list) and len(target) == 2 and _is_int_vec6(target[0]) and _is_int_vec6(target[1])):
            raise ValueError(f"Invalid PAIR target shape: {target}")
        t0, t1 = tuple(target[0]), tuple(target[1])
        if exp_pairs is not None and (t0, t1) not in exp_pairs:
            raise ValueError(f"PAIR target not in independently generated candidate set: {(t0, t1)}")
        allowed_extra.add(("alpha", t0))
        allowed_extra.add(("beta", t1))
    else:
        raise ValueError(f"Unknown scope: {scope}")

    acc = [Fraction(0)] * 6
    has_strict = False
    for coeff, tag, vec in terms:
        if not isinstance(coeff, int) or isinstance(coeff, bool) or coeff <= 0:
            raise ValueError(f"Invalid coefficient: {coeff}")
        if not _is_int_vec6(vec):
            raise ValueError(f"Invalid vector: {vec}")
        tv = (tag, tuple(vec))
        if tv not in valid_prem and tv not in allowed_extra:
            raise ValueError(f"Invalid (tag, vec) for level={level}, scope={scope}: {tv}")
        if tag in STRICT_TAGS:
            has_strict = True
        fc = Fraction(coeff)
        for k in range(6):
            acc[k] += fc * vec[k]
    if not has_strict:
        raise ValueError("Certificate has no strict inequality term")
    if any(x != 0 for x in acc):
        raise ValueError(f"Certificate linear combination nonzero: {acc}")


def run_negative_tests(sample_rec, by2, by3, exp_als, exp_bes, exp_pairs):
    ms = tuple(tuple(x) for x in sample_rec["ms"])
    v2 = build_valid_premise_tags(ms, by2, by3, False)
    v23 = build_valid_premise_tags(ms, by2, by3, True)
    cert = sample_rec["certs"][0]
    # Ensure baseline passes
    verify_single_cert(cert, v2, v23, exp_als, exp_bes, exp_pairs)

    # Test 1: Mutate coefficient
    bad1 = copy.deepcopy(cert)
    bad1["terms"][0][0] += 1
    try:
        verify_single_cert(bad1, v2, v23, exp_als, exp_bes, exp_pairs)
        raise RuntimeError("NEGATIVE TEST 1 FAILED: accepted mutated coefficient")
    except ValueError:
        pass

    # Test 2: Mutate support vector
    bad2 = copy.deepcopy(cert)
    bad2["terms"][0][2][0] += 1
    try:
        verify_single_cert(bad2, v2, v23, exp_als, exp_bes, exp_pairs)
        raise RuntimeError("NEGATIVE TEST 2 FAILED: accepted mutated support vector")
    except ValueError:
        pass

    # Test 3: Guaranteed-invalid row tag
    bad3 = copy.deepcopy(cert)
    bad3["terms"][0][1] = "__INVALID_TAG__"
    try:
        verify_single_cert(bad3, v2, v23, exp_als, exp_bes, exp_pairs)
        raise RuntimeError("NEGATIVE TEST 3 FAILED: accepted invalid row tag")
    except ValueError:
        pass

    # Test 4: Unknown certificate level
    bad4 = copy.deepcopy(cert)
    bad4["level"] = "99M"
    try:
        verify_single_cert(bad4, v2, v23, exp_als, exp_bes, exp_pairs)
        raise RuntimeError("NEGATIVE TEST 4 FAILED: accepted unknown level")
    except ValueError:
        pass
    return 4


def main():
    t0 = time.time()
    archive_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    manifest_path = archive_dir / "manifest_6m.json"
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    print("1/7 Verifying SHA-256 hashes and byte sizes...", flush=True)
    for fname, meta in manifest["files"].items():
        p = archive_dir / fname
        actual_sz = p.stat().st_size
        actual_sha = sha256_file(p)
        assert actual_sz == meta["bytes"], f"Size mismatch for {fname}: {actual_sz} != {meta['bytes']}"
        assert actual_sha == meta["sha256"], f"SHA-256 mismatch for {fname}"
    print("    OK (all hashes match).", flush=True)

    print("2/7 Reconstructing canonical 230,230 multiset universe & OPT[M]...", flush=True)
    all_configs = list(combinations_with_replacement(STATES, 6))
    assert len(all_configs) == 230230
    opt, opt_checked = build_opt_sets()
    assert opt_checked == manifest["opt_generator_verification"]["nonincreasing_triples_checked"]
    for M in range(16):
        assert [list(u) for u in opt[M]] == manifest["opt_generator_verification"]["opt_sets"][str(M)]
    by2, by3 = build_rs_tables()
    print(f"    OK (230,230 multisets indexed; {opt_checked} OPT triples checked).", flush=True)

    print("3/7 Verifying all 206,479 filter-eliminated witnesses (with ms binding)...", flush=True)
    seen_indices = set()
    n_filt = 0
    with gzip.open(archive_dir / "filter_eliminated_6m.csv.gz", "rt", encoding="utf-8") as gf:
        r = csv.DictReader(gf)
        for row in r:
            cidx = int(row["config_idx"])
            assert 0 <= cidx < 230230
            ms = tuple(tuple(map(int, tok.split(","))) for tok in row["ms"].split(";"))
            validate_ms(ms, all_configs[cidx], cidx)
            i, j = int(row["i"]), int(row["j"])
            c = (int(row["c_r"]), int(row["c_s"]))
            d = (int(row["d_r"]), int(row["d_s"]))
            d0a, d0b, d1a, d1b = int(row["d0a"]), int(row["d0b"]), int(row["d1a"]), int(row["d1b"])
            assert 0 <= i < j < 6
            assert valid_state(*c) and valid_state(*d)
            a, b = ms[i], ms[j]
            assert c[0] + d[0] == a[0] + b[0] and c[1] + d[1] == a[1] + b[1]
            assert d0a == H[c[0]] - H[a[0]] and d0b == H[d[0]] - H[b[0]]
            assert d1a == H[c[1]] - H[a[1]] and d1b == H[d[1]] - H[b[1]]
            assert d0a + d0b >= 0 and d1a + d1b >= 0 and (d0a + d0b > 0 or d1a + d1b > 0)
            ra, sa, rb, sb = H[a[0]], H[a[1]], H[b[0]], H[b[1]]
            agb = (ra > rb) or (sa > sb)
            bga = (rb > ra) or (sb > sa)
            ok = (agb and bga) or (agb and not bga and d0a >= 0 and d1a >= 0) or \
                 (bga and not agb and d0b >= 0 and d1b >= 0) or \
                 (not agb and not bga and d0a >= 0 and d0b >= 0 and d1a >= 0 and d1b >= 0)
            assert ok, f"Invalid filter witness at config_idx={cidx}"
            assert cidx not in seen_indices
            seen_indices.add(cidx)
            n_filt += 1
    assert n_filt == 206479
    print(f"    OK ({n_filt:,} witnesses verified & bound to canonical multisets, {time.time()-t0:.1f}s).", flush=True)

    print("4/7 Verifying all 153,263 Motzkin certs, targets, & 949,673 pair coverage...", flush=True)
    cert_configs = {}
    n_certs = 0
    n_pairs = 0
    n_2m_dom_strict_used = 0
    sample_bundle = None
    with gzip.open(archive_dir / "certificates_6m.jsonl.gz", "rt", encoding="utf-8") as cf:
        for line in cf:
            rec = json.loads(line)
            cidx = rec["config_idx"]
            assert isinstance(cidx, int) and not isinstance(cidx, bool) and 0 <= cidx < 230230
            ms = tuple(tuple(x) for x in rec["ms"])
            validate_ms(ms, all_configs[cidx], cidx)
            assert cidx not in seen_indices
            seen_indices.add(cidx)
            assert isinstance(rec["was_zero_canon"], bool)
            cert_configs[cidx] = (rec["was_zero_canon"], rec["n_expanded_pairs"])

            exp_p, exp_als, exp_bes = expanded_opt_candidate_sets(ms, opt)
            assert len(exp_p) == rec["n_expanded_pairs"]

            need_3m = any(c["level"] == "23M" for c in rec["certs"])
            v2 = build_valid_premise_tags(ms, by2, by3, False)
            v23 = build_valid_premise_tags(ms, by2, by3, True) if need_3m else None

            if sample_bundle is None:
                sample_bundle = (rec, exp_als, exp_bes, exp_p)

            has_global = False
            cov_al = set()
            cov_be = set()
            cov_pair = set()
            for cobj in rec["certs"]:
                verify_single_cert(cobj, v2, v23, exp_als, exp_bes, exp_p)
                if cobj["level"] == "2M" and any(t[1] == "move2_dom_strict" for t in cobj["terms"]):
                    n_2m_dom_strict_used += 1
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

            if not has_global:
                for al, be in exp_p:
                    if al not in cov_al and be not in cov_be and (al, be) not in cov_pair:
                        raise AssertionError(f"Uncovered pair for config_idx={cidx}")
            n_pairs += len(exp_p)
    assert n_certs == manifest["counts"]["total_certificates_stored"]
    assert n_pairs == 949673
    print(f"    OK ({n_certs:,} certs, {n_pairs:,} expanded pairs, 2M move2_dom_strict used={n_2m_dom_strict_used}, {time.time()-t0:.1f}s).", flush=True)

    print("5/7 Verifying all 3,589 zero-canonical-OPT[M] configs (uniqueness & bijection)...", flush=True)
    n_true = 0
    n_neg = 0
    xref_list = []
    with gzip.open(archive_dir / "zero_opt_6m.jsonl.gz", "rt", encoding="utf-8") as zf:
        for line in zf:
            rec = json.loads(line)
            cidx = rec["config_idx"]
            assert isinstance(cidx, int) and not isinstance(cidx, bool) and 0 <= cidx < 230230
            ms = tuple(tuple(x) for x in rec["ms"])
            validate_ms(ms, all_configs[cidx], cidx)
            cat = rec["category"]
            assert not canon_opt_pairs_nonempty(ms, opt), f"Expected empty canonical OPT at {cidx}"
            if cat == "HAS_EXPANDED_OPT":
                assert cidx in cert_configs and cert_configs[cidx][0] is True
                assert cert_configs[cidx][1] == rec["n_expanded_pairs"]
                xref_list.append(cidx)
            else:
                assert cidx not in seen_indices
                seen_indices.add(cidx)
                exp_p, _, _ = expanded_opt_candidate_sets(ms, opt)
                assert len(exp_p) == 0
                if cat == "TRUE_EMPTY":
                    for A in combinations(range(6), 3):
                        B = tuple(i for i in range(6) if i not in A)
                        rA, sA = sum(ms[i][0] for i in A), sum(ms[i][1] for i in A)
                        rB, sB = sum(ms[i][0] for i in B), sum(ms[i][1] for i in B)
                        ha = any(any(v[p] - H[ms[A[p]][0]] != 0 for p in range(3)) for v in by3.get((rA, sA), ()))
                        if ha:
                            hb = any(any(v[p + 3] - H[ms[B[p]][1]] != 0 for p in range(3)) for v in by3.get((rB, sB), ()))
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
                            if any(d.values()) and any(has_necessary_positive_prefix(d, Ao) for Ao in Aos):
                                pos_a = True
                                break
                        if not pos_a:
                            continue
                        pos_b = False
                        for v in by3.get((rB, sB), ()):
                            d = {B[p]: v[p + 3] - H[ms[B[p]][1]] for p in range(3)}
                            if any(d.values()) and any(has_necessary_positive_prefix(d, Bo) for Bo in Bos):
                                pos_b = True
                                break
                        assert not pos_b, f"NONZERO_ALL_NEG_PREFIX violated at {cidx}"
                    n_neg += 1
                else:
                    raise ValueError(f"Unknown zero category {cat}")

    xref_set = set(xref_list)
    expected_zero_certs = {cidx for cidx, (was_zero, _) in cert_configs.items() if was_zero}
    assert len(xref_list) == 786
    assert len(xref_list) == len(xref_set), "Duplicate HAS_EXPANDED_OPT cross-references found"
    assert xref_set == expected_zero_certs, "Cross-reference set does not match was_zero_canon cert records"
    assert n_true == 979 and n_neg == 1824
    print("    OK (979 TRUE_EMPTY, 1,824 NONZERO_ALL_NEG_PREFIX, 786 unique 1-to-1 cross-refs).", flush=True)

    print("6/7 Checking exact 230,230 universe partition...", flush=True)
    assert len(seen_indices) == 230230 and seen_indices == set(range(230230))
    print("    OK (bijection with all 230,230 canonical multisets verified).", flush=True)

    print("7/7 Running 4 deliberate negative corruption tests...", flush=True)
    s_rec, s_als, s_bes, s_p = sample_bundle
    n_neg_tests = run_negative_tests(s_rec, by2, by3, s_als, s_bes, s_p)
    print(f"    OK ({n_neg_tests}/4 deliberate corruptions rejected).", flush=True)

    dt = time.time() - t0
    print(f"\n=== VERIFICATION PASSED: 0 FAILURES ({dt:.2f}s) ===")


if __name__ == "__main__":
    main()