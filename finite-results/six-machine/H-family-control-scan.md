# Six-machine H-family control scan and depth-3 core inspection

**Record date:** 2027-01-01  
**Status:** Exploratory results reported by the project owner; not independently replayed in this repository.  
**Model:** Six machines, states \(S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\}\), 230,230 unordered multisets for each payoff profile.

This note preserves the reported H-family control scans and the baseline depth-3 core inspection. It is not a theorem statement and does not upgrade the six-machine archive claim to PASS.

## 1. H-family controls

Six profile scans are reported complete. Each completed scan has zero depth-3 survivors.

| Profile | H | Increments ΔH | Filter eliminated | Depth-3 configurations | Depth-3 pairs | Survivors |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Strictly convex | (0,1,3,6,10,15) | (1,2,3,4,5) | 228,074 | 0 | 0 | 0 |
| Step / linear tail | (0,0,1,2,3,4) | (0,1,1,1,1) | 219,564 | 396 | 8,052 | 0 |
| Baseline | (0,0,3,4,6,7) | (0,3,1,2,1) | 206,479 | 986 | 5,767 | 0 |
| Perturb A | (0,0,3,4,6,8) | (0,3,1,2,2) | 223,089 | 409 | 3,365 | 0 |
| Perturb B | (0,1,3,4,6,7) | (1,2,1,2,1) | 179,257 | 672 | 4,252 | 0 |
| Big double kink | (0,0,5,6,11,12) | (0,5,1,5,1) | 221,216 | 520 | 3,360 | 0 |

The ordinary linear profile \(H=(0,1,2,3,4,5)\), with increments \((1,1,1,1,1)\), reportedly had all 230,230 configurations survive the initial filter and timed out before completion. Its status is **ABSTAIN**; it must not be counted as a zero-survivor scan. Reported runtimes are 181.9 seconds for the step/linear-tail profile and 128.9 seconds for the big-double-kink profile.

## 2. Baseline depth-3 core inspection

The baseline core inspection reports 986 depth-3 configurations and 4,302 certificates.

- Non-trivial core: 271 configurations.
- Reported configuration memberships: 179 GLOBAL_23M and 169 dom_strict.
- dom_strict certificates: 552, split into 39 m2ds-only, 381 m3ds-only, and 132 both.
- GLOBAL_23M signature (move2_single, move3_single, pos): 91/179 certificates (50.8%).

A reported two-line certificate example is associated with configuration  
\(((0,2),(0,2),(0,5),(1,2),(4,4),(4,4))\):

\[
1\,\texttt{move2\_single}\ [0,0,-6,0,0,6]
+6\,\texttt{move3\_dom\_strict}\ [0,0,1,0,0,-1]=0.
\]

This example does not use alpha or beta.

Top reported dom_strict signatures:

| Signature | Count |
| --- | ---: |
| (beta, move3_dom_strict, move3_single) | 136 |
| (beta, move2_single, move3_dom_strict, move3_single) | 49 |
| (beta, move2_dom_strict, move2_single, move3_dom_strict, move3_single) | 44 |
| (beta, lemma1, move3_dom_strict) | 32 |

### Reported double-kink incidence

| Certificate class | Certificates | Both 2 and 4 | Only 2 | Only 4 | Neither |
| --- | ---: | ---: | ---: | ---: | ---: |
| trivial_2term_certs | 2,445 | 65.8% | 12.8% | 17.6% | 3.8% |
| nontriv_nonstrict_certs | 1,305 | 83.9% | 5.4% | 9.3% | 1.4% |
| dom_strict_certs | 552 | 89.9% | 1.1% | 7.2% | 1.8% |
| global_23m_certs | 179 | 88.3% | 8.9% | 2.8% | 0.0% |

**Counting warning:** these four class counts sum to 4,481, greater than the stated 4,302 total certificates. They therefore overlap or use different counting conventions. They must not be treated as a disjoint partition until the source definitions establish otherwise. Likewise, if the 179 and 169 figures are configuration-level memberships whose union is exactly the 271-core, their intersection would be 77; that interpretation needs confirmation.

## 3. Convexity interpretation

Define increments by

\[
\Delta_j=H(j)-H(j-1),\qquad j=1,\ldots,5,
\]

and local second differences by

\[
\delta_j=\Delta_{j+1}-\Delta_j,\qquad j=1,\ldots,4.
\]

The step profile has increments \((0,1,1,1,1)\), which are nondecreasing. It is discretely convex, but not strictly convex. Consequently, the observed scan does not support a dichotomy of “strictly convex versus non-convex.” The evidence is consistent with the following narrower observations:

1. The one tested profile with strictly increasing increments closed at depth 2.
2. Profiles with repeated or decreasing adjacent increments admitted depth-3 candidates, and their completed scans reported zero survivors.
3. The all-equal-increment linear profile is not yet complete.

The identity \(H(3)+H(3)=H(4)+H(2)\) in the step profile is a concrete tie cancellation. It explains why a discretely convex but non-strict profile can produce depth-3 candidates. It does not establish a universal depth-3 upper bound.

The claim that the non-trivial core concentrates near positions with \(\delta_j\le0\) is an empirical association. It is not yet a support theorem.

## 4. Candidate conjectures — not proved

The following are candidates for precise statements once “depth,” “candidate,” “pair,” “survivor,” and “core” have exact mathematical definitions:

- **Depth-2 conjecture:** for the declared six-machine model, strictly increasing increments are sufficient for depth-2 closure for every nondecreasing payoff profile in that class.
- **Depth-3 conjecture:** determine whether depth 3 suffices for all nondecreasing payoff profiles, or only for a narrower class. The completed profiles do not resolve the universal quantifier.
- **Core-location conjecture:** depth-3 core support is concentrated on levels adjacent to nonpositive local second differences. The denominator and meaning of “concentrated” must be specified.

A random perturbation batch with a forced local plateau or drop at increment positions 1 or 3 can falsify a proposed depth-3 sufficiency claim by producing one valid survivor. A finite batch with no survivors adds empirical evidence only.

## 5. Reproducibility and closure status

The inspection/control scripts (including the reported `inspect_6m_core.py`), exact profile-input bundle, output archives, raw logs, Python version, commands, runtimes for each profile, and SHA-256 hashes have not yet been imported into this repository. The existing six-machine README also records that the main archive/manifest/verifier/log package is not yet imported.

Therefore:

- Reported completed-profile results: **unverified / pending replay**.
- Ordinary linear profile: **ABSTAIN due to timeout**.
- Universal H-family depth-2/depth-3 claims: **OPEN**.
- No progress score or theorem status is upgraded by this note alone.

Required next artifacts: source scripts; complete profile list and exact integer/rational H data; per-profile raw output; hashes; clean-checkout replay command; exact definition of the filter and all depth counters; and a finished ordinary-linear run.
