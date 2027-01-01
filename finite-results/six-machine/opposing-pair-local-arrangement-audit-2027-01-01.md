# Opposing-pair threshold: complete local-support arrangement audit

**Record date:** 1 January 2027  
**Disposition:** local support classification PASS; global six-machine lower bound OPEN / ABSTAIN.

## 1. Model and question

The payoff profile is
\[
H_a=(0,a,a+1,a+3,a+6,a+10),
\]
and the audited parameter is \(a=5/2\). The relevant stability notion excludes the Pareto-positive cone
\[
\mathcal P=\{(g_0,g_1):g_0\ge0,\ g_1\ge0,\ g_0+g_1>0\}.
\]
An opposing pair consists of two disjoint resource-preserving triple moves, with strictly positive weighted gains in different coordinates, under the same six positive machine weights.

The exact global target remains
\[
a_{\rm opp}=\inf\mathcal A=5/2.
\]
An exact equal-weight witness on
\[
C=((0,0),(1,1),(1,4),(2,5),(5,5),(5,5))
\]
has 4-stable interval \((5/2,3)\), so the upper bound \(a_{\rm opp}\le5/2\) is established. The remaining obligation is the global lower bound.

## 2. Complete local triple-support arrangement

The state space has 21 states, hence
\[
\binom{21+3-1}{3}=1,771
\]
unordered triple supports.

For each support, the calculation constructs the rational arrangement of every local coordinate-gain zero line in the open positive three-weight simplex. It represents every 2-cell, 1-cell, and 0-cell by exact rational points, and checks every resource-preserving triple replacement using exact integer gain signs.

The corrected full-range result is:

| Quantity | Count |
|---|---:|
| Triple supports in universe | 1,771 |
| Arrangement face representatives | 4,107,859 |
| Locally 3-stable representatives | 2,622 |
| Triple types with some locally stable weight face | 264 |
| Supports allowing a locally stable positive coordinate-0 move | 22 |
| Such coordinate-0 representatives | 508 |
| Supports allowing a locally stable positive coordinate-1 move | 18 |
| Such coordinate-1 representatives | 597 |
| Ordered coordinate-0 / coordinate-1 support pairs | 396 |

This closes the local support-classification obligation at \(a=5/2\): every possible triple support has been considered, and only the 38 listed candidate supports can carry the corresponding locally stable improving move.

### Consolidation correction

The first aggregation double-counted the five support indices in the overlap \([1110,1115)\), by selecting both chunks \([1105,1115)\) and \([1110,1120)\). The missing non-overlapping slice \([1115,1120)\) was recomputed and the manifest was consolidated again.

Corrected totals are **4,107,859** arrangement representatives and **2,622** locally stable representatives. The former totals 4,124,181 and 2,623 are withdrawn.

The corrected consolidated JSON has SHA-256:

19ce763abd0321d7e24b55119c2901c39f45b5f14c109f80b7dcfad2a5dfbe83

The 159 partition chunks cover exactly \([0,1771)\), with no gaps or overlaps; 10 overlapping/auxiliary files were ignored. Every listed chunk's byte size and SHA-256 matched its manifest entry, and the chunk totals reproduce the consolidated counts.

## 3. Representative-pair screen

Pairing the 508 coordinate-0 and 597 coordinate-1 representatives gives
\[
508\cdot597=303,276
\]
representative pairs, across 396 support-type pairs.

All 303,276 representative pairs were eliminated by the nine necessary 2+2 four-machine coalition tests. No representative survived those tests.

This is only a representative-point screen. Mixed four-machine gain hyperplanes can cut through the interior of a product of local arrangement cells. Eliminating selected representatives does not eliminate every point in those cells.

## 4. Product-cell cover: verified inventory, restricted parameterization

The saved product-cell shard inventory has 69 JSON files covering 284 of the 396 support-pair indices. The exact inventory checks found:

| Quantity | Count |
|---|---:|
| Product simplices processed | 241,153 |
| Simplices with a uniform four-machine blocker found | 241,108 |
| Unresolved simplices | 45 |
| Processed support-pair indices | 284 / 396 |

Unresolved counts are: pair 20 (6), 36 (14), 289 (5), 317 (10), and 335 (10). Missing support-pair ranges are \([1,20)\), \([21,36)\), \([37,56)\), \([330,334)\), and \([341,396)\).

All 69 shard byte sizes and SHA-256 values match the manifest. The shard ranges have no duplicates; each shard's total equals its blocked plus unresolved count; and each per-pair subtotal reproduces the shard total.

### Important normalization correction

The product-cell implementation independently normalizes the weights on the two triple supports and concatenates the two normalized triples. This sets
\[
\sum_{i\in A}u_i=1,\qquad \sum_{i\in B}v_i=1,
\]
which fixes the two triple total weights to be equal.

A general six-machine positive weight ray has one additional relative-mass parameter. After global normalization it has the form
\[
\lambda=(t u,(1-t)v),\qquad 0<t<1.
\]
A mixed four-machine gain depends on \(t\). Therefore the current product triangulation omits a dimension and covers only the equal-total-mass slice \(t=1/2\), not the full five-dimensional projective six-weight domain.

Accordingly, the 241,108 blocker counts are valid only for that equal-mass slice. They are not arbitrary-weight exclusion certificates. Also, the current shard JSON stores aggregate covered counts rather than the identity of the selected blocking move for every covered simplex; the files are not self-contained per-simplex proof certificates.

The correct next geometric problem is to cover the product of the two local weight cells with the additional relative-mass variable \(t\), using exact rational subdivisions of \((0,1)\), and to persist the selected coalition, replacement, and gain vectors for each covered simplex.

## 5. Scope and remaining obligations

Established:
- the exact equal-weight upper witness and its 4-stable interval \((5/2,3)\);
- arbitrary-weight exclusions for the declared \(K_{pq}\) core family and the two separately audited core/filler families;
- complete local triple-support arrangement at \(a=5/2\) over all 1,771 unordered triple supports;
- the representative-pair screen result for its 303,276 selected representatives;
- integrity and arithmetic reconciliation of the 69 product-cell inventory shards.

Not established:
- continuous exclusion over all six-machine weights on each pair of local cells;
- complete product-cell coverage (284/396 cases only; 45 simplices unresolved);
- a proof that one uniform four-machine blocker covers all points of every product cell;
- an unrestricted global lower bound for arbitrary six-machine configurations and arbitrary positive real weights.

**Current global disposition: OPEN / ABSTAIN.** The local support classification is complete, but it is not yet a global 4-stability exclusion. The conjecture \(a_{\rm opp}=5/2\) remains unproved.

## 6. Artifact provenance

Local audit files used:
- exact_local_weight_arrangement_all1771_a5_2.py
- consolidate_exact_arrangement_1771.py
- exact_local_weight_arrangement_all1771_a5_2_CONSOLIDATED.json
- exact_product_cell_triangulation_cover_a5_2.py
- product_cell_cover_partial_manifest_a5_2.json
- the 69 listed exact_product_cell_triangulation_cover_a5_2_*.json shards.

The generator source, 159 arrangement partition chunks, corrected consolidated JSON, and 69 product-cell shards are local audit artifacts and have not all been imported into this GitHub branch. This documentation update is not a clean-clone replay package.
