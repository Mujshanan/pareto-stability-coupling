# Six-machine baseline: independent exact replay record

**Result: PASS for the declared six-machine finite model and the scope below.**

Replay date: 2027-01-01  
Source branch: `Pareto-Stability-Coupling-Analysis`  
Source commit: `cf52955e4727b5f34d5177cb3351afb32633bc2e`  
Model: (S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\}\), six-machine multisets, (H=(0,0,3,4,6,7)).  
Pareto cone: (\mathcal P=\{(a,b):a\ge0, b\ge0, a+b>0\}\).

## Exact input identities

| Input | Git blob SHA | Bytes | SHA-256 |
|---|---|---:|---|
| `manifest_6m.json` | `db4c2b418bc6e6c8e024653226f3753313435ae2` | 4,026 | Git blob identity above |
| `filter_eliminated_6m.csv.gz` | `06272f50da8073c4d932d7bda1c90c95c711ccee` | 961,213 | `6d3cc9c51347908154c54443dafd0014637e5ccc2ee1f2d3cffcae1d8f342a94` |
| `zero_opt_6m.jsonl.gz` | `4d00e692a8f11d5f5cd55180f065f4b514311107` | 50,225 | `b251416272e83f796ac4e7836fc8bc7f856eb217a51f7fccddac2055e260bff2` |
| `certificates_6m.jsonl.gz` | `b02551df1bccaefe285e7f5a20f70229d8bb504d` | 1,674,131 | `a8a11cdc393abfa684c52bbf34f60c5b0dbacb5210eaf2276eb26f6c4cf35dfb` |
| `verify_6m_archive.py` | `19a3526f69d4128b771b19ad62dfe8c83e56b65c` | 25,756 | Source file on this branch |

All three compressed archive sizes and SHA-256 hashes match the manifest exactly. Their uncompressed payloads parse as 206,479 filter rows, 3,589 zero-OPT records, and 20,948 certificate records.

## Independent checks executed

The replay used a separate JavaScript implementation in the connected execution runtime. It did not import or execute the repository's Python verifier; it independently reconstructed the finite universe, OPT sets, replacement tables, premise rows, candidate sets, Motzkin identities, and archive partition. Integer vector arithmetic used exact `BigInt`, not floating-point arithmetic.

| Check | Result |
|---|---:|
| Canonical six-machine multisets | 230,230 |
| OPT triples checked for (M=0,\ldots,15) | 56 |
| OPT sets compared against manifest | All 16 totals match |
| Filter-eliminated witnesses checked | 206,479 |
| Certificate-bearing configurations | 20,948 |
| Stored Motzkin certificate objects | 153,263 |
| 2M / 23M certificates | 148,961 / 4,302 |
| Canonical OPT pairs | 310,976 |
| Expanded OPT pairs | 949,673 |
| Zero-canonical records | 3,589 |
| `TRUE_EMPTY` records recomputed | 979 |
| `NONZERO_ALL_NEG_PREFIX` records recomputed | 1,824 |
| `HAS_EXPANDED_OPT` cross-references | 786 |
| Full configuration-index partition | 230,230 / 230,230 |

For every certificate record, the replay:
- bound `config_idx` to the reconstructed canonical multiset;
- regenerated the admissible 2M and 2M+3M premise rows from feasible resource-preserving moves and the declared ordering conditions;
- regenerated the expanded OPT candidate target sets;
- checked certificate scope, level, target membership, row validity, positive integer multipliers, presence of a strict row, and the exact six-coordinate Motzkin identity;
- checked coverage of every expanded candidate pair by an AL, BE, PAIR, or GLOBAL certificate.

The recomputed certificate coverage-object counts were 123,007 AL_2M, 2,799 AL_23M, 15,633 BE_2M, 1,324 BE_23M, 9,804 GLOBAL_2M, 179 GLOBAL_23M, and 517 PAIR_2M. These count certificate objects by scope/level; they are not the manifest's pair-coverage totals.

The zero-canonical pass recomputed canonical OPT emptiness for all 3,589 records; verified the 979 `TRUE_EMPTY` cases and 1,824 all-negative-prefix cases; and checked that the 786 `HAS_EXPANDED_OPT` records form an exact one-to-one cross-reference with the certificate records whose `was_zero_canon` flag is true.

Four deliberate negative controls were rejected: mutated coefficient, mutated support vector, invalid premise tag, and unknown certificate level.

## Evidence boundary

This is an independent exact replay of the archive against the declared finite state space, payoff, resource-conservation rules, Pareto cone, ordering premises, and OPT/Abel reduction encoded by the verifier. It supports the **baseline six-machine finite theorem** for the declared model and the disjoint complementary-triple obstruction.

It does not establish:
- arbitrary machine counts or arbitrary state spaces/payoff maps;
- overlapping-triple cases;
- the stronger single-reallocation Recovery Lemma;
- the separate (H=(0,a,a+1,a+3,a+6,a+10)) Separation Conjecture;
- the exploratory H-family depth-3 control scans or the unresolved 4,481-versus-4,302 core-count conventions.

The Python verifier is present at the recorded source blob, but this replay record must not be read as claiming that the Python file itself was executed. The independent JavaScript replay is the execution evidence recorded here.
