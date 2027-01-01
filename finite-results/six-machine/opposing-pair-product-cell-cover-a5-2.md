# Partial exact product-cell blocker cover at a = 5/2

**Status: PARTIAL / OPEN. This is not a proof of the global lower bound.**

## Scope

An exact local arrangement over all 1,771 unordered triple supports identifies 38 candidate supports: 22 supporting a locally stable positive first-coordinate move and 18 supporting a locally stable positive second-coordinate move. Their Cartesian product contains 396 ordered support-pair cases.

For each processed support pair, the calculation forms the product of the two normalized local weight cells, triangulates it into rational simplices, and searches all 15 four-machine coalitions of the resulting six-machine configuration.

A product simplex is marked covered only when one concrete four-machine redistribution has both gain coordinates nonnegative at every simplex vertex and strictly positive total gain at at least one vertex. By affine linearity, this gives a Pareto-positive move on the simplex relative interior. This is a sufficient uniform-cover criterion. Failure to find one such move does not imply that the simplex contains a stable witness.

## Current saved shard inventory

| Measure | Count |
|---|---:|
| Saved JSON shards | 69 |
| Support-pair indices with saved results | 284 / 396 |
| Product simplices processed | 241,153 |
| Simplices with a uniform blocker found | 241,108 |
| Unresolved simplices | 45 |

Processed index ranges (half-open): [0,1), [20,21), [36,37), [56,330), [334,341).

Missing ranges: [1,20), [21,36), [37,56), [330,334), [341,396).

Unresolved simplices occur at support-pair indices 20 (6), 36 (14), 289 (5), 317 (10), and 335 (10). These are coverage obligations, not counterexamples.

## Critical trust boundary

The 69 available shards reconcile internally: for every shard, product_simplices = blocked_simplices + unresolved_simplices, and per-pair counts sum to shard totals. The processed pair-index set has no duplicates.

However, the successful blocker identity is **not stored per simplex** in the current shard format; only aggregate covered counts are stored. The included generator can recompute the decisions, but the saved JSON shards are not self-contained proof certificates for the 241,108 covered simplices. A certificate-producing revision should persist the selected coalition, replacement states, and gain vectors for every successful simplex, followed by an independent replay checker.

The current shards cover only 284 of the 396 support-pair indices. The 45 unresolved simplices have not been discharged. Even a complete cover of these products would remain scoped to the 38 candidate supports; it would not by itself prove the global lower bound without a proof that the support reduction captures every possible opposing pair.

## Reproduction

The accompanying bundle contains the 69 saved shards, the consolidated 1,771-support local-arrangement input, a portable range-based generator, an inventory checker, and a one-pair generator replay. The replay of range [0,1) reproduced the saved pair counts exactly.

Bundle SHA-256: 0f5896f6002902f75f4525808829ea45b2cb1527eec0533b27c6c2f4f49ae600.

The generator uses Python and NumPy; its geometric and blocker checks use exact fractions.Fraction arithmetic. The inventory checker validates shard consistency, not the missing per-simplex blocker identities.

## Correct conclusion

This is substantial partial evidence that many local-cell products are uniformly excluded by concrete four-machine Pareto blockers. It does **not** establish that all products are covered, does not discharge the unresolved simplices, and does not settle configurations outside the 38 candidate supports. Therefore the global claim A intersect (1,5/2) = empty remains **OPEN / ABSTAIN**, and the global critical-value statement a_opp = 5/2 remains conjectural.


## Audit correction — full support coverage and missing relative scale (1 January 2027)

A separate exact local-arrangement run now covers all 1,771 unordered triple supports at the fixed boundary parameter (a=5/2). Its corrected consolidation has 4,107,859 arrangement-face representatives, 2,622 locally stable representatives, 264 triple types with stable weight faces, and exactly 38 candidate supports with a locally stable positive-coordinate move (22 for coordinate 0 and 18 for coordinate 1). The 159 non-overlapping chunks partition ([0,1771)); the corrected consolidated JSON SHA-256 is `19ce763abd0321d7e24b55119c2901c39f45b5f14c109f80b7dcfad2a5dfbe83). This closes the local support enumeration at (a=5/2), not the global six-machine exclusion for all (a<5/2).

**More important: the product-cell parameterization omits one degree of freedom.** In the current generator, the two triple weight vectors are normalized separately and then concatenated. This imposes equal total weight on the two triples. A general six-weight ray, after global normalization, is
[
lambda=(t u,(1-t)v),qquad 0<t<1,
]
where (u) and (v) are separately normalized triple weight vectors. Mixed four-machine gains depend on (t). Thus the current product triangulation covers only the slice (t=1/2), not the full five-dimensional projective weight domain. The 241,108 uniform-blocker counts must be read only on that equal-total-mass slice.

The current representative-pair screen has the same scale restriction: concatenating separately normalized local rays tests representative pairs with equal triple total weights. It is not a screen of every relative mass.

Accordingly, the 69-shard inventory remains a verified partial computation on a restricted slice. It has 284/396 support-pair cases processed and 45 unresolved simplices, and its shard files store aggregate counts rather than each successful blocker identity. It cannot establish arbitrary-weight exclusion.

**Revised next step:** add (t) as an explicit fifth projective coordinate, subdivide the local-cell product with the additional parameter t in (0,1), persist a concrete blocking coalition/replacement/gain pair on every covered simplex, and independently replay the certificates. The full local-support arrangement is now complete at (a=5/2); the mixed four-machine cover over the relative-mass coordinate is not.
