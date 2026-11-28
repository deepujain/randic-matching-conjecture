# Checkpoint 2: exact-artifact integration review

Date: 28 November 2026 UTC. Independent AI mathematical integration audit. I read the complete current `manuscript.tex` and `HARMONIC-BOUND.md`, compared the harmonic argument against the accepted source proof and its independent review, inspected the manuscript diff against HEAD, and checked the structural report's one-word correction. No numerical experiment, core edit, compilation, literature search, spawning, or publication was performed.

## Verdict

**PASS. No blocking mathematical or integration flaw found.** The actual manuscript and harmonic note correctly state and prove the ceiling bound, sharp universal harmonic asymptotic coefficient, and sharp rank consequence. The Randić proof is unchanged byte-for-byte from the accepted previous checkpoint. The structural cosmetic correction is verified exactly and closes its source-hash gap.

This verdict checks mathematical content and integration. It does not certify literature priority, external human peer review, proof-assistant verification, or PDF layout. The saved PDF hash below identifies the supplied output; I did not independently recompile or visually inspect that PDF in this task.

## Exact inspected artifacts

| Artifact | SHA-256 |
| --- | --- |
| `manuscript.tex` | `0a18d3a0da22d8d52c682f2945432025b35c83d7d8d99e7b700f05df60ad81c1` |
| `HARMONIC-BOUND.md` | `c27e7b509b96fe897744c20cdb5e060a147c9f1e1b907505e1421f32a7738828` |
| `output/pdf/manuscript.pdf` | `9f8c5cc5683465d26f396efb3f4d8b3bd598c564e0071cdc6a137b1c53f670fd` |
| `research/overnight-harmonic-constants.md` | `3f09593fa4e214c126fa6a94c10d264b07eea7df02a35c8ec816187c80c85a95` |
| `research/overnight-harmonic-next.md` | `dbad06a3b22e27bd3a0a3bacdff61bc3244621b5e502450d046e03fc3536e5e0` |
| `research/overnight-harmonic-constants-review.md` | `8e88373ccca0f4f7dd5c009dcab5c5896d6e388053e2de2d087e53f299980eb3` |
| `research/overnight-asymptotic-next.md` | `d3d24c6a02f6dfb5ebbcc6566f6ab087d8899cfe5f39f8a8c94c34252a8017ee` |
| `research/overnight-structural-review.md` | `8a56b6f0abdbfe8c6c4eb8a18c37bf685198a7cf0b916e5896f6e478ffeb8d50` |

## Harmonic integration checks

| Integrated statement or proof step | Verdict |
| --- | --- |
| Abstract distinguishes Randić and harmonic indices | PASS |
| Ceiling assertion F<=ceil(H)(ceil(H)+1)/2 | PASS |
| Isolates, nonempty H>=1, edgeless F=H=0 | PASS |
| Prefix internal-edge deficit and boundary degree D>0 | PASS |
| Prefix mass bound with original degrees | PASS |
| At most 3H vertices of degree greater than 3H | PASS |
| Three degree thresholds and loss of at most 3H matching mass | PASS |
| Original-degree reciprocal factor T_B and medium volume | PASS |
| Weighted Cauchy P²<=H_B T_B | PASS |
| Product lower bound after substituting P>=F-3H | PASS |
| Heavy-vertex harmonic charge at least 2-12/sqrt(H) | PASS |
| Finite inequality conditions H>=36 and F>3H | PASS |
| Nonnegative outer factor permits a negative finite bracket | PASS |
| Absolute, uniform O(F^(1/4)) error | PASS |
| Perfect-matching sharpness witness with a=4b² | PASS |
| Rank certificate of feasible mass r/2 used in correct direction | PASS |
| Rank error O(r^(1/4)) and sharp leading coefficient two | PASS |
| Matching, fractional matching and saturation distinguished | PASS |
| Construction attribution and unresolved priority stated | PASS |

The compact integrated proof preserves every estimate needed by the accepted proof. In particular, the same graph degrees are used before and after zeroing fractional weights; no graph deletion or index monotonicity is assumed. The compression of the product step is sound: x-HK/x increases for x>0, so replacing retained mass by F-3H weakens the lower bound in the required direction.

The big-O assertion is universal as stated. In the class H<3sqrt(F), the coarse bound gives sqrt(F/3)<=H<3sqrt(F). For sufficiently large F this ensures H>=36 and F>3H, so the finite inequality applies uniformly. The accepted independent proof even supplies the explicit all-graph remainder H>=2sqrt(2F)-1024F^(1/4). Small F is absorbed by an absolute constant because the proposed leading term divided by F^(1/4) stays bounded there. The manuscript does not need to print that crude constant to justify its existing big-O statement.

The harmonic rank assertion does not merely replace F by a smaller number inside an uncontrolled error term. The proof applies to every feasible fractional mass, and the earlier determinant-cycle argument provides the specific mass r/2. Therefore H>=2sqrt(r)-O(r^(1/4)) follows directly. The both-parts-matched example has nonzero block-inverse denominator ab-1, rank a+b, and harmonic index 4b+O(1), so the rank sharpness claim is justified.

The abstract and theorem correctly say that the leading coefficients are optimal asymptotically. They do not assert the false finite lower bounds without error terms. The separate Randić asymptotic coefficient remains explicitly undetermined, so the new harmonic sharpness is not accidentally transferred to R.

The harmonic note received a final evidence-link update during this review. I reread its complete revised contents. Reversing only the new sharp-constant audit link and explicit-1024 evidence sentence restores its initially inspected hash `d9783bea66845b5008edaf38719d9d89ba12b1bd0f6fb60857d13b444565445d`. The table above records the accepted revised bytes. The mathematical proof is unchanged; the added evidence statement agrees with the actual audit. PASS.

## Previous Randić proof: exact preservation

`git show HEAD:manuscript.tex` has SHA-256

`8fdf46aeedd298c1815d574f00e2da2316993d2ce0174f2ef24a3a9d3f68d0fb`,

which is the accepted revised manuscript hash in `research/overnight-integrated-review.md`. The current section span beginning at `Statement and classical inputs` and ending immediately before the new `The harmonic index` section is byte-for-byte identical to that prior file's corresponding span ending before `Literature scope and reproducibility`.

Thus the main Randić theorem, disconnected order-bound justification, complementary-weight proof, sum-of-squares identity, rank bridge, asymptotic refinement and family calculations have not changed mathematically or textually. The new title, abstract addition, harmonic section, literature caveat and construction bibliography entry do not modify those proofs. I also reread the full current manuscript; no conflicting new claim was introduced elsewhere.

## Structural correction: hash gap closed

The independent structural review accepted source hash

`4a1cab2aa1905dd2a6f2328c31e1c1aa8f899b08f3c6eb8f5d3a58635c0c82cc`

and noted the inaccurate phrase “incidence block.” The current structural source has exactly one occurrence of “biadjacency.” Replacing that single word with “incidence” in memory restores the accepted hash exactly. This establishes that the entire change is the advertised one-word terminology correction; no formula, hypothesis, inequality direction, or proof was altered.

**PASS for the corrected structural artifact** at SHA-256 `d3d24c6a02f6dfb5ebbcc6566f6ab087d8899cfe5f39f8a8c94c34252a8017ee`. The earlier structural review's mathematical verdict carries over to these corrected bytes.

## Disposition

The exact inspected manuscript and harmonic note pass this integration gate. No core correction is requested. This review does not elevate the bounded literature audit into a novelty certification and does not count independent AI agents as external human referees. Any subsequent substantive source edit requires a new identified-artifact check.
