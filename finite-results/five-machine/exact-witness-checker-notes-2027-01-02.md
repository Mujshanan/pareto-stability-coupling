# Supplied-vertex checker for UNIV_3 triple-move candidates

The standard-library checker `verify_triple_blockers_exact.py` checks the move data and the rational points supplied in `fresh_triple_search_630.json`.

## Replay

```bash
python verify_triple_blockers_exact.py \
  --archive certificates_5m.jsonl.gz \
  --search fresh_triple_search_630.json \
  --pairwise pairwise_feasible_reconstruction.json
```

For the current artifacts it checks 630 pairwise-feasible rows, 2,653 screen-passing move candidates, 4,799 exact rational vertex/move evaluations, and 2,653 supplied zero-face tests. The candidate-count fields in these 630 rows sum to 656,609.

The 286 alternative moves in the separate 41-record fresh-search report are a subset of the screen-passing moves. The 203 archived stored moves are checked by a separate exact active-set replay. The mathematically verified blocker-record lower bound is therefore 203 + 41 = 244 records; the 2,653 screen-passing move candidates must not be reported as 2,653 independently verified blockers.

## What the checker verifies

For every listed candidate it checks archive binding of old states, exact preservation of both resource totals, recomputed five-coordinate gains from (H=(0,0,3,4,6,7)), and nonnegative gains at every supplied rational point. It also checks the zero-total-gain face condition on the convex hull of those supplied points.

## Trust boundary

This checker does **not** regenerate or prove completeness of the pairwise-feasible polytope vertex sets. It therefore validates the supplied-point screen, not the global blocker property for all 2,653 candidates. The 203 archived stored blockers and 286 fresh alternative moves have their separate exact active-set validations as documented in the reconstruction report; do not transfer that validation to every other screen-passing candidate.

The 630-row artifact's candidate-count fields sum to 656,609. The separate 427-record fresh alternative search reports 435,206 candidates on its target set. These are different scopes. The historical 332,285/29 and 42/398 counts remain unreplayed.

The 386 records not eliminated by the 244 verified blocker records are not certified stable. Four-machine moves, exporter completeness, and global theorem transfer remain open.
