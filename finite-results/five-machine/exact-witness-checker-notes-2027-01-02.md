# Exact witness checker for UNIV_3 triple blockers

The standard-library checker `verify_triple_blockers_exact.py` independently validates the supplied blocker witness data against the archived source records using `fractions.Fraction`.

## Replay

```bash
python verify_triple_blockers_exact.py \
  --archive certificates_5m.jsonl.gz \
  --search fresh_triple_search_630.json \
  --pairwise pairwise_feasible_reconstruction.json
```

Expected result for the current artifacts:

- archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`
- 630 pairwise-feasible records
- 244 records with supplied blocker moves
- 2,653 labelled blocker moves
- 4,799 exact vertex/move evaluations
- 2,653 exact zero-face tests

The 286 moves in the separate 41-record fresh-search report are a subset of these supplied moves; the other 203 records overlap the archived stored-blocker population. This witness checker is not a replay of candidate generation.

## Exact predicate

For every supplied move it checks:

1. The old states match the archived states on the listed support.
2. Both resource totals are preserved.
3. The two five-coordinate gain vectors recompute from (H=(0,0,3,4,6,7)).
4. At every supplied normalized nonnegative rational vertex, both weighted gains are nonnegative.
5. The zero-total-gain face has no strictly positive point. Since both gains are nonnegative on all vertices, this face is the convex hull of vertices where their sum is zero; it contains a strictly positive point exactly when every coordinate is positive in at least one such zero-face vertex.

## Trust boundary and limitations

This checker validates the supplied rational vertices and blocker list. It does **not** independently regenerate the pairwise polytope vertices, re-enumerate all triple replacements, or prove candidate-generation completeness. The search artifact reports 656,609 candidates summed over its 630 rows; the separate 427-record fresh alternative-search report records 435,206 candidates under its explicitly stated target/search run. These are different scopes and must not be conflated.

The 41 fresh alternative-blocker records and 286 labelled moves match entries in the supplied search artifact, but that matching does not establish the search's exhaustiveness. The historical 332,285/29 and 42/398 counts remain unreplayed. The 386 records not eliminated by the current pairwise/stored/fresh tests are not certified stable. Four-machine moves, exporter completeness, and global theorem transfer remain open.

Checker SHA-256: `29eb87cf56d0aff1268286e9309105815b9c779ee9ac03db11b5c6b45e477743`.
