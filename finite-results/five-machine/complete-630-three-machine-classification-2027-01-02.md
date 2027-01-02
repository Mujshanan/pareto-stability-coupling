# Complete three-machine classification of the 630 pairwise-feasible records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 630 pairwise-feasible five-machine records now have a disjoint classification under the declared universe of all labelled three-machine supports and all ordered resource-preserving replacement triples.

| Class | Records | Exact evidence |
|---|---:|---|
| Uniformly blocked by a single triple move | 244 | 203 archived stored moves + 41 fresh alternative blockers, exact active-set replay |
| Stable at at least one admissible positive weight | 378 | Exact rational weight witnesses |
| Blocked at every admissible positive weight by a family of moves | 8 | Exact Farkas certificates over forced one-coordinate-zero gain vectors |
| **Total** | **630** | Disjoint and exhaustive partition |

## The 378 stable-weight witnesses

The exact witness manifest supplies one positive integer weight ray for each of 378 records. The verifier checks strict admissibility and enumerates every ordered resource-preserving triple replacement on all ten supports.

Exact replay: **PASS**, 378 witnesses, 380,603 candidate moves checked, zero failures.

Manifest SHA-256: `1c424aa85ade3a334ef24e96550c5276016ed55414e1f73cbe6f5efb8c36608a`.

Witness verifier Git blob ID: `3d469ae80a94dfc18323987847feba7a8d6a5928`.

## The 8 family-coverage certificates

For each record, enumerate all triple moves with one gain coordinate identically zero. If a positive weight had no improving move, every corresponding nonzero gain vector (g) would satisfy (gcdotlambdale0).

Let (Alambdale0) collect nonnegative-weight constraints, closed pairwise-ratio inequalities, and the forced gain vectors. Exact nonnegative rational multipliers (y) satisfy (y^T A=t^T):
- Seven records have (t=(1,1,1,1,1)), contradicting (sum_ilambda_i=1).
- Record 41004 has (t=(1,0,0,0,0)), contradicting strict positivity (lambda_0>0).

Independent exact replay rebuilt 8,227 candidate moves, 786 distinct forced gain vectors, and 955 constraint rows; all eight rational identities passed.

Certificate SHA-256: `fd1a9f095b0abeb12c96b282e3803985c3e74f23c619af735ede17338439c75b`.

Farkas verifier Git blob ID: `367312df08b9c18867ae7f3c863f5d3a4d0dc770`.

## Partition replay

The partition manifest is `complete_630_three_machine_partition_manifest.json`. Run:

```bash
python verify_630_three_machine_partition.py \
  --archive certificates_5m.jsonl.gz \
  --manifest complete_630_three_machine_partition_manifest.json \
  --output complete_630_partition_replay.json
```

Exact replay: **PASS**; 630 archived records, four disjoint classes, zero overlaps, and the union equals the pairwise-feasible set.

## Interpretation and scope

The triple-move family covers the entire positive-weight domain on 252 records (244 by one move, 8 by a family), and does not cover the entire domain on 378 records. The 378 witnesses establish existence of a non-improving weight, not stability at every weight.

This classification is complete for the declared three-machine replacement universe on the 630 pairwise-feasible records. It does not cover four-machine moves, establish archive exporter completeness, or transfer the finite result to a global theorem.