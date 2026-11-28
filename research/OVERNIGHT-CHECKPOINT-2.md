# Overnight checkpoint 2: the sharp harmonic leading coefficient

The harmonic branch now proves, for all finite simple graphs,

    F <= ceil(H)[ceil(H)+1]/2,
    H >= 2sqrt(2)sqrt(F) - O(F^(1/4)),
    H >= 2sqrt(rank(A)) - O(rank(A)^(1/4)).

Here F is maximum fractional matching mass and H is the ordinary harmonic index. Both asymptotic leading coefficients are optimal by published construction patterns. These are not finite inequalities without an error term. The bound's publication priority remains unconfirmed.

## Why this is more than parameter tuning

The first degree-prefix charging bound gave only asymptotic coefficient sqrt(2). Optimizing that bound alone cannot supply the sharp value. The new argument uses it to bound the number of high-degree vertices, separates three degree scales, retains almost all fractional matching mass among low-degree vertices, and controls the discarded intermediate degree volume. Very heavy vertices then cost almost two each on a disjoint set of edges. A product bound balances those two costs and gives coefficient 2sqrt(2).

The complete proof is in HARMONIC-BOUND.md and the revised manuscript. The asymptotic error has an absolute constant; an independent review supplies the loose explicit coefficient 1024 as a uniformity certificate, not an optimized finite bound.

## Independent evidence

- Original degree-prefix argument: `research/overnight-harmonic-next.md`.
- Independent prerequisite review: `research/overnight-harmonic-review.md`.
- Sharp coefficient derivation: `research/overnight-harmonic-constants.md`.
- Fresh adversarial reconstruction, including explicit error, matching sharpness and rank certificate: `research/overnight-harmonic-constants-review.md`.
- Primary literature comparisons and remaining overlap risks: `research/overnight-harmonic-literature.md`.
- Exact integrated-artifact review passed: `research/overnight-checkpoint-2-review.md`, with source/PDF hashes and closure of the structural terminology edit.

The universal harmonic proof is analytical. No numerical process was used in this checkpoint, and the earlier 33,868 small-graph Randić checks are not evidence proving it.

## Other branch

A separate Randić theorem reaches coefficient 3/2^(1/3) relative to F^(2/3) when a partition has h=o(F) hubs and only o(m) edges internal to its parts. The parameter lemma, structural asymptotics and examples have mathematical review and targeted source comparison. See `research/overnight-asymptotic-next.md`, `research/overnight-structural-review.md`, and `research/overnight-structural-literature.md`.

That conditional result does not establish the optimal unrestricted Randić leading coefficient. A new reduction report isolates the remaining issue: vertex deletion may increase the Randić index by shrinking hub degrees. Its new localization lemmas are exploratory until independently audited. No monotonicity under deletion is assumed.

## Delivery and continuing work

The main manuscript now contains both universal index results; the structural Randić branch remains a research supplement. The built-in compiler and Tectonic export succeeded. All six rendered PDF pages were inspected. The visualization and README explain the new result and preserve prior-art attribution.

The first overnight checkpoint was published as commit `7607b3c4c6fd6e5d70d185c12fc9668f89dd6909`; its Pages deployment succeeded. This second checkpoint does not finish the authorized overnight campaign. The existing 08:00 Pacific hard stop, numerical budget, and no-contact/no-submission limits remain in force.
