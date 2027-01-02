# Representative witnesses for all 30 overlap-one support pairs

**Date:** 2 January 2027  
**Scope:** one deterministic representative from the stored Motzkin archive for each ordered pair (`triple_opt` support, opposite-coordinate strict-move support) with intersection size one. The table is an index; each JSON witness stores the full A/B proof object.

## Coverage

The archive hash is `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`. The extractor rechecks all 29,403 integer Farkas identities and finds zero failures. It selects exactly 30 witnesses, one for every ordered support pair in the complete 30-pair universe.

Machine labels are zero-based. T is the `triple_opt` support; S is the opposite-coordinate strict triple-move support. `proof_ref` locates the proof object inside the branch. The source record index, stage, and row kind are included for locating the complete witness in the JSON.

| T support | S support | Shared machine | Record | Stage | Proof | Coordinates (T,S) | Strict row kind |
|---|---|---:|---:|---|---|---|---|
| `012` | `034` | 0 | 3756 | S2B | `proofs[0]` | (1,0) | `move_coupled_strict` |
| `012` | `134` | 1 | 3731 | S2B | `proofs[0]` | (1,0) | `move_coupled_strict` |
| `012` | `234` | 2 | 5840 | S2B | `proofs[0]` | (1,0) | `move_coupled_strict` |
| `013` | `024` | 0 | 9963 | S2A | `proofs[1]` | (0,1) | `move_dom_strict` |
| `013` | `124` | 1 | 10005 | S2A | `proofs[1]` | (0,1) | `move_dom_strict` |
| `013` | `234` | 3 | 19602 | S2B | `proofs[3]` | (1,0) | `move_coupled_strict` |
| `014` | `023` | 0 | 9927 | S2A | `proofs[2]` | (0,1) | `move_dom_strict` |
| `014` | `123` | 1 | 9927 | S2A | `proofs[2]` | (0,1) | `move_dom_strict` |
| `014` | `234` | 4 | 3407 | S2B | `proofs[2]` | (1,0) | `move_coupled_strict` |
| `023` | `014` | 0 | 26716 | S2A | `proofs[3]` | (0,1) | `move_dom_strict` |
| `023` | `124` | 2 | 9963 | S2A | `proofs[3]` | (0,1) | `move_dom_strict` |
| `023` | `134` | 3 | 3731 | S2B | `proofs[3]` | (1,0) | `move_coupled_strict` |
| `024` | `013` | 0 | 6688 | S2A | `proofs[3]` | (0,1) | `move_dom_strict` |
| `024` | `123` | 2 | 4464 | S2A | `proofs[1]` | (0,1) | `move_dom_strict` |
| `024` | `134` | 4 | 3407 | S2B | `proofs[4]` | (1,0) | `move_coupled_strict` |
| `034` | `012` | 0 | 5666 | S2A | `proofs[2]` | (0,1) | `move_dom_strict` |
| `034` | `123` | 3 | 1550 | S2A | `proofs[2]` | (0,1) | `move_dom_strict` |
| `034` | `124` | 4 | 1484 | S2A | `proofs[2]` | (0,1) | `move_dom_strict` |
| `123` | `014` | 1 | 9912 | S2A | `proofs[7]` | (0,1) | `move_dom_strict` |
| `123` | `024` | 2 | 6582 | S2A | `proofs[5]` | (0,1) | `move_dom_strict` |
| `123` | `034` | 3 | 562 | S2B | `proofs[3]` | (1,0) | `move_coupled_strict` |
| `124` | `013` | 1 | 6688 | S2A | `proofs[8]` | (0,1) | `move_dom_strict` |
| `124` | `023` | 2 | 1567 | S2A | `proofs[4]` | (0,1) | `move_dom_strict` |
| `124` | `034` | 4 | 562 | S2B | `proofs[4]` | (1,0) | `move_coupled_strict` |
| `134` | `012` | 1 | 5666 | S2A | `proofs[5]` | (0,1) | `move_dom_strict` |
| `134` | `023` | 3 | 600 | S2A | `proofs[1]` | (0,1) | `move_dom_strict` |
| `134` | `024` | 4 | 1559 | S2A | `proofs[5]` | (0,1) | `move_dom_strict` |
| `234` | `012` | 2 | 4553 | S2A | `proofs[2]` | (0,1) | `move_dom_strict` |
| `234` | `013` | 3 | 3470 | S2A | `proofs[2]` | (0,1) | `move_dom_strict` |
| `234` | `014` | 4 | 9912 | S2A | `proofs[13]` | (0,1) | `move_dom_strict` |

## Interpretation and limits

The table establishes that all 30 possible ordered support pairs have representative witnesses in the stored archive. It does not prove exporter completeness or that every opposing pair in the archive has overlap one. The same extraction finds 1,919 overlap-two and 291 identical-support pair occurrences; overlap one is a motif class, not a universal overlap law.

This does not recover the original `UNIV_3` classifier or prove the global five-machine theorem. The separate exact necessary-stability audit still leaves 409 records not eliminated by its current pairwise and stored-triple tests; those records are not certified stable.

## Replay identities

- Bundle SHA-256: `de77aa0836c660c868b600b9fa86734a84e941b3fc601b8b8a5fd98da8f9f9ad`
- Witness extractor SHA-256: `c797b3b6a93c61e2be90d2edb30c7ad5d8efa3dccaaa8004a3bdafd85813bf9d`
- Witness JSON SHA-256: `a4ee18e1d4d59bc7f52503aae5cc85c6472394dd9682fbcece2e53896ebcd046`
- Aggregate checker SHA-256: `e8423e4ae4dba3399c76465ac31547545864d1e056cea0e36c6d430e56e589ad`
- Aggregate report SHA-256: `2921a4badd4f1683e8be2e5738abaaaca1be261ca70bc4b781f69fb219591efe`

The ZIP includes the original archive, both replay scripts, both JSON reports, and run instructions. A fresh clone still needs that exact source archive to reproduce the extraction.
