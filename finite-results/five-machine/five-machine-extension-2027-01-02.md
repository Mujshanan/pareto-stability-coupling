# Five-machine move check for the 378 stable-weight witnesses

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The all-five-machine replacement universe requires all five states to change and preserves both resource totals. Exact dynamic programming counts **13,002,776** such replacements over the 630 pairwise-feasible records.

For the 378 records with supplied positive-weight stability witnesses, the full all-five-changed universe was enumerated and checked at each supplied weight:
- **7,543,734** candidate replacements.
- **378** witness records.
- **Zero** Pareto-improving violations.

The checker validates strict pair-domain admissibility and evaluates both weighted gains with exact integer arithmetic (NumPy is used only to vectorize the integer computations).

Combined with the earlier exact pair, triple, and four-machine checks:
- 244 records have a uniform triple blocker.
- 8 records are blocked at every admissible positive weight by a family of triple moves.
- 378 records have a supplied positive weight with no improving move involving two, three, four, or five machines.

This completes the move-size classification for the declared five-machine model and archive. It does not prove archive exporter completeness or a theorem for configurations outside the finite archive.