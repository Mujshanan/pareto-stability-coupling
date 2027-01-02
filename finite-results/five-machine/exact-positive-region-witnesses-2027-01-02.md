# Exact witnesses for nonempty triple-move regions

**Archive SHA-256:** `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

The exploratory LP screen has now been converted into an exact **lower bound** on the number of nonempty blocking regions.

## Exact witness result

Across all 427 target records:

- 435,206 nonidentity triple replacements were enumerated.
- 340,943 distinct nonidentity ordered gain-pair predicates ((G^0,G^1)) remain after deduplication.
- **195,345 distinct predicates have explicit rational witnesses** (lambda).
- Every witness satisfies, by exact `Fraction` arithmetic:
  - (sum_ilambda_i=1);
  - every weak pairwise-domain inequality;
  - every strict condition, including (lambda_i>0) and open ratio endpoints;
  - (lambdacdot G^0geq0);
  - (lambdacdot G^1geq0);
  - (lambdacdot(G^0+G^1)>0).

An independent second pass regenerated the exact pairwise domain from the archive and rechecked all **195,345/195,345** stored rational witnesses. Zero failures.

Witness bundle:
- Uncompressed JSON SHA-256: `5a4496ec05dd0f31f720af7dc622f0680981cc3cc5dbee37e9fce9686e9ce130`.
- Gzip SHA-256: `5ef6621fe3572023bdf440c802009e1e2e97b3d39b75ddcf4070540087acda8b`.
- Compressed bundle is attached to the associated ChatGPT research thread as `exact_positive_region_witnesses_427.json.gz`.

## What is not proved

The remaining **145,598 distinct predicates** did not produce a positive floating-point LP result. They are **unresolved**, not proved empty: no exact Farkas infeasibility certificates have been generated for them.

Thus 195,345 is an exact lower bound on nonempty distinct blocking regions, not an exact total count. It is also not a union-coverage result. A large number of individually nonempty regions may still fail to cover the positive domain, or may jointly cover it.

## Next obligation

Generate exact infeasibility certificates for the remaining predicates (or mark numerically ambiguous cases ABSTAIN). Then solve the union-coverage problem over the exact nonempty regions, including lower-dimensional faces and strict endpoints. Four-machine moves and global theorem transfer remain separate.


## Independent replay

The standalone checker `verify_positive_region_witnesses.py` regenerates the pairwise ratio intervals from the archive and verifies every stored rational witness. Run:

```bash
python verify_positive_region_witnesses.py \
  --archive certificates_5m.jsonl.gz \
  --witnesses exact_positive_region_witnesses_427.json.gz
```

The checker binds both inputs by SHA-256 and fails closed on any mismatch, malformed record, domain violation, or gain-predicate violation. The gzip witness bundle is attached to the research thread; its exact SHA-256 is recorded above.
