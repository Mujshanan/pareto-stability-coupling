# Four-machine extension of the 378 stable-weight witnesses

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 378 exact positive-weight witnesses that were already checked against every three-machine move were tested against the complete four-machine replacement universe as well.

## Exact candidate universe

For each four-machine support among the five machines:
- enumerate every ordered replacement quadruple from (S^4), where (S={(r,s):0le rle sle5});
- preserve both resource totals exactly;
- exclude the identity replacement.

Across all 630 pairwise-feasible records, this gives **5,262,195** candidate four-machine replacements. The 378 stable-weight records account for **3,050,827** of them.

## Result

- 378 witness records checked.
- 3,050,827 four-machine candidates checked at their supplied positive weights.
- **Zero** Pareto-improving four-machine moves found.
- Full 630-record four-machine candidate count independently regenerated: 5,262,195.
- Maximum integer dot-product bound: 79,511,040, safely below the signed 64-bit limit; all gain calculations are exact integer arithmetic.

The verifier also checks that the witness IDs match the stable-weight class in the disjoint 630-record partition manifest and rechecks strict pairwise-domain admissibility.

## Consequence

The finite classification now extends from support sizes 3 to **support sizes 3 and 4**:

- 252 records are blocked at every admissible weight by triple moves (244 by a single move, 8 by a family).
- The other 378 records each have at least one admissible weight with no improving move of support size three **or four**.

This does not establish stability at every weight on those 378 records. It also does not cover five-machine moves, archive exporter completeness, or global theorem transfer.

## Replay

```bash
python verify_joint_coverage_3_4_witnesses.py \
  --archive certificates_5m.jsonl.gz \
  --witnesses joint_coverage_stable_weight_witnesses_2027-01-02.json \
  --partition complete_630_three_machine_partition_manifest.json \
  --output joint_coverage_3_4_witness_replay.json
```

Local exact replay: **PASS**. Verifier SHA-256: `d4d1e7604d3693840187821d1c933444861ff71acef1e39dad96833a145cb8f7`.