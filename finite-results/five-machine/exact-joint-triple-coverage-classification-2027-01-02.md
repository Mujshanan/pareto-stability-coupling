# Exact joint-coverage classification for the 630 pairwise-feasible records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The previous open question was whether different triple moves could jointly cover the feasible positive-weight domain even when no single move blocks the entire domain. The result is now classified for every one of the 630 pairwise-feasible archive records.

## Complete partition

| Class | Records | Meaning |
|---|---:|---|
| Archived stored-move blockers | 203 | One archived triple move blocks every feasible positive weight. |
| Fresh uniform blockers | 41 | One alternative triple move blocks every feasible positive weight. |
| Stable-weight witnesses | 378 | An exact admissible positive weight exists where no move in the declared triple universe improves. |
| Family-covered records | 8 | No stable positive weight exists; a family of moves covers the entire domain. |
| **Total** | **630** | Complete partition of the pairwise-feasible records. |

Thus the triple-move family covers the whole positive-weight domain on **252 records** (244 by a single uniform blocker, 8 by a family), while it does not cover the whole domain on **378 records**.

## The 378 stable-weight witnesses

The exact witness manifest gives one positive integer weight ray for each of 378 records. The verifier:
- binds each record to the recovered archive;
- checks strict positivity and every open pairwise-ratio endpoint;
- enumerates all ten labelled three-machine supports and all ordered resource-preserving replacement triples from (S^3), excluding identity;
- recomputes both gain vectors and checks that no move has both weighted gains nonnegative with positive total gain.

Exact replay: **PASS**, 378 witnesses, 380,603 candidate moves checked, zero failures.

Manifest SHA-256: `1c424aa85ade3a334ef24e96550c5276016ed55414e1f73cbe6f5efb8c36608a`.
Witness verifier Git blob ID: `3d469ae80a94dfc18323987847feba7a8d6a5928`.

## The 8 family-covered records: exact Farkas certificates

For each of the eight records, enumerate all triple moves with one gain vector identically zero. If a positive weight were stable, every corresponding nonzero gain vector (g) would have to satisfy (gcdotlambdale0).

Let (Alambdale0) collect:
- (-lambda_ile0) for nonnegative weights;
- the closed pairwise-ratio inequalities defining the feasible cone;
- every distinct nonzero gain vector from a move whose other gain vector is identically zero.

The certificate supplies exact nonnegative rational multipliers (y) such that (y^T A=t^T). For seven records, (t=(1,1,1,1,1)), contradicting (sum_ilambda_i=1). For record 41004, (t=(1,0,0,0,0)), contradicting (lambda_0>0). Therefore every admissible positive weight is improved by at least one move in this family.

Independent exact replay:
- 8,227 candidate moves enumerated.
- 786 unique forced gain vectors.
- 955 constraint rows rebuilt.
- 61 exact pairwise-polytope vertices and 51,322 active sets reconstructed.
- Strict positive-domain nonemptiness checked for all 8 records.
- All 8 rational Farkas identities passed; zero failures.

Certificate SHA-256: `fd1a9f095b0abeb12c96b282e3803985c3e74f23c619af735ede17338439c75b`.
Farkas verifier Git blob ID: `86f478468fd036011998c3d81ff1b76d0380d1e5`.

## Disjoint partition replay

The complete partition manifest is `complete_630_three_machine_partition_manifest.json`. Run:

```bash
python verify_630_three_machine_partition.py \
  --archive certificates_5m.jsonl.gz \
  --manifest complete_630_three_machine_partition_manifest.json \
  --output complete_630_partition_replay.json
```

Exact replay: **PASS**; 630 archived records, four disjoint classes, zero overlaps, and the union equals the pairwise-feasible set.

## Scope boundary

This is a complete classification for the declared three-machine replacement universe on the 630 pairwise-feasible records. It does not cover four-machine moves, establish archive exporter completeness, or transfer the finite result to a global theorem. The 378 stable-weight witnesses establish existence of a non-improving weight, not stability at every weight.