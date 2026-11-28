# Overnight checkpoint 11: the sharp unrestricted Randić coefficient

28 November 2026 UTC. The paid-edge proof determines the unrestricted asymptotic coefficient:

    R >= [3/2^(1/3)] F^(2/3) - O(F^(3/5)).

The implicit constant is absolute. The leading coefficient is approximately 2.38110, and a known matched complete-bipartite family attains it. Together with r<=2F, the sharp asymptotic rank multiplier is (2/3)^(3/2), approximately 0.54433, in r/R^(3/2). The previously established all-graph multiplier two remains the sharp uniform finite constant.

## Proof and independent checks

The original-degree proof splits nonhub internal contributions into used matching weight and unused weight. Unused weight pays the rise in cross-edge weights when simplifying their denominators, leaving at most f/sqrt(B) unpaid. The used matching contribution remains available. A separate termwise bound handles the hub denominator change before applying the bipartite cross-graph index bound. No matching is transferred to that graph, and no general index monotonicity is assumed.

Low original degree support bounds the matching reciprocal volume by half the cross-edge count plus a controlled error. Two thresholds D=F^(2/5), B=F^(4/5), followed by scalar minimization, give the exact leading coefficient and quantified remainder. The proof explicitly establishes a positive retained matching mass and cross-edge count before division.

- [Complete source](overnight-randic-hub-credit.md), SHA-256 0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a.
- [First independent audit](overnight-randic-hub-credit-review.md), SHA-256 6e8b5cbb371014e862ec6ca35f2e4293bd2b52a336163adfdf329bb3990b6632.
- [Second independent audit](overnight-randic-hub-credit-second-review.md), SHA-256 d25f3ee685b1881e9b1febec9312b61b65922e945623dc967e5aba6cd2753f39.
- [Integrated manuscript audit](overnight-manuscript-sharp-randic-review.md), accepting manuscript SHA-256 ecd8b2c3c27b02f2b83da91622d2dcc76441990019538deb5a9482e6dd0dd1a1.
- [Bounded priority comparison](overnight-randic-sharp-priority.md).

The lead read both complete proof audits and the integrated manuscript audit, reconstructed the payment and thresholds, and checked source hashes. The current ten-page paper contains the complete sharp Randić proof and the earlier sharp asymptotic harmonic proof. The exact eventual finite harmonic result and bounded-mass compression remain reviewed supplements for final consolidation.

## Significance and limits

The inspected 2024 Akbari et al. paper already supplies this target coefficient and matched bipartite construction, while its proved nearly-perfect-matching theorem has a smaller leading coefficient. The new written proof closes that specific asymptotic gap for unrestricted graphs, including fractional matching number. The construction and classical Cauchy/spectral tools retain attribution.

Two genuinely new targeted literature queries found no direct duplicate; this is bounded evidence, not a novelty certificate. Historical priority remains unconfirmed. No zero-error finite bound with coefficient 3/2^(1/3), best remainder exponent, full extremal classification, proof-assistant verification, external human refereeing, submission or award claim is made.

## Validation and continuity

Native LaTeX compilation succeeded. Export used the existing Tectonic runtime; the resulting PDF has ten pages and every rendered page was visually inspected. The Chrome test passed all three witness values, every drawn vertex/edge count, example switching and mobile overflow; the refreshed screenshot was inspected. The first sandboxed browser launch failed, and the same authorized check passed with the necessary process permission. No code change was needed for that environment failure.

No numerical search was launched. Overnight usage remains 2.879625 measured seconds plus 108 seconds conservatively charged, with no active numerical reservations. Symbolic work has no seeds. All roles inherited the session settings without model overrides; exact provider/model versions are not asserted.

The next bounded tasks are a harmonic finite-threshold improvement, independent review of regular-component envelopes, and a Randić remainder/stability exploration. Candidate harmonic core extensions remain outside this published checkpoint until separately reviewed. The lead alone edits shared files and publishes. Hard search deadline remains 16:00 UTC; final integration starts by 15:30 UTC.
