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
