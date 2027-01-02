# Full support-size 2–5 stability replay for the 378 witnesses

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 378 exact positive-weight witnesses were checked against every nontrivial resource-preserving redistribution on every possible support size in a five-machine system.

## Exact candidate counts

| Support size | Candidates across all 630 records | Checked at the 378 witnesses |
|---:|---:|---:|
| 2 | 41,212 | 24,255 |
| 3 | 656,609 | 380,603 |
| 4 | 5,262,195 | 3,050,827 |
| 5 | 17,649,574 | 10,238,213 |
| **Total** | **23,609,590** | **13,693,898** |

The support-size-3 count is the full 630-record universe; it is distinct from the 435,206-candidate fresh search on the 427-record target used for the blocker search.

## Result

- 378 witnesses checked.
- 13,693,898 exact integer candidate evaluations across support sizes 2–5.
- **Zero** Pareto-improving moves found.
- The 378 witnesses were checked against the strict positive pairwise domain, including open ratio endpoints.
- Maximum dot-product bound: 79,511,040, safely below the signed 64-bit limit; the verifier checks the bound before using integer arrays.

The 252 remaining records are blocked at every admissible positive weight by the already certified triple-move family (244 by one uniform move, 8 by a family).

## Complete finite classification

For the recovered 630 pairwise-feasible archive records:
- 252 are blocked for every admissible positive weight by a triple move.
- 378 each have an admissible positive weight with no improving move on any support size 2, 3, 4, or 5.

Thus the declared five-machine finite problem is fully classified with respect to all nontrivial support sizes. The 378 witnesses do not establish stability at every weight. Archive exporter completeness and transfer to a global theorem remain open.

## Replay

```bash
python verify_all_support_sizes_2_to_5.py \
  --archive certificates_5m.jsonl.gz \
  --witnesses joint_coverage_stable_weight_witnesses_2027-01-02.json \
  --partition complete_630_three_machine_partition_manifest.json \
  --output all_support_sizes_2_to_5_replay.json
```

Local exact replay: **PASS**. Verifier SHA-256: `6955f108477d1901e800eeb0ab8c340e92b044238685e7ef073316f3a255f71d`. Replay SHA-256: `6481efca6af5fb7378e4a0cf2667f8dca8f91c3fe2764d943c6282a498edae6a`.