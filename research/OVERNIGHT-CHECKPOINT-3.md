# Overnight checkpoint 3: a fixed harmonic error and a failed Randić transfer

The harmonic theorem now has an absolute additive error:

    H >= sqrt(8F)-285,       H >= 2sqrt(rank(A))-285.

Here H is the ordinary harmonic index and F is maximum fractional matching mass. The leading coefficients remain optimal, by the credited published construction families. The constant 285 is conservative and is not claimed optimal. This improves the growing O(F^(1/4)) error in checkpoint 2 to O(1).

## New proof mechanism

The previous proof discarded intermediate-degree contributions and paid a growing error for them. The replacement assigns each high-degree vertex the effective weight min(1,d/(2P)), where P is the fractional matching mass retained among low-degree vertices. The same effective weight bounds its contribution to the reciprocal Cauchy factor and is paid by its harmonic cross edges. This gives the finite inequality

    8F <= H^2+60H^3/P+324H^4/P^2+24H,

under P>0 and 2P>=3H. The argument keeps original graph degrees throughout. A large-H case and the earlier ceiling bound cover every graph and give 285 explicitly. No numerical process is part of this proof.

The source proof is `research/overnight-harmonic-remainder.md`; the independent reconstruction is `research/overnight-harmonic-remainder-review.md`. Review caught a finite-formula scope ambiguity at the edgeless graph, which was closed by explicitly requiring a nonempty graph before dividing by F-3H. The universal theorem had already handled that case separately.

The current manuscript and readable note received a separate exact-artifact PASS in `research/overnight-checkpoint-3-review.md`. Both the native compiler and Tectonic export succeeded. A one-point overfull line was reflowed, rereviewed, and compiled without warnings. All six final rendered pages were inspected. The visualization passed its existing switching, drawing-count and mobile checks and its screenshot was refreshed.

## Randić branch: accepted lemmas, rejected shortcut

The mass-localization and induced-structure lemmas in `research/overnight-extremal-reduction.md` passed independent audit in `research/overnight-extremal-reduction-review.md`. They do not control the Randić index after degrees are recomputed.

Two increasingly precise negative results now identify the problem:

- `research/overnight-randic-three-scale.md`, audited in `research/overnight-randic-deletion-review.md`, refutes a generic O(hub count) deletion loss. Its first example is retained by the specific scale-selection rule, so that example alone did not settle the actual proposed transfer.
- `research/overnight-selected-budget.md`, audited in `research/overnight-selected-budget-review.md`, then refutes the actual fixed-threshold budget. A negligible-matching-mass gadget is retained by that rule and loses hub degree on deletion; its recomputed index makes R(G')/R(G) tend to infinity. The example can be connected and even have all retained gadget vertices saturated in an optimal matching.

These are counterexamples to proposed proof steps, not to the unrestricted sharp Randić conjecture. The earlier localization remains valid, the conditional structural theorem remains valid, and the unrestricted sharp coefficient remains unresolved. An adaptive reduction or a direct original-degree argument is still needed. The failed budget must not be reused as an unproved convenient lemma.

## Literature and ongoing work

The sharp-coefficient harmonic audit in `research/overnight-harmonic-sharp-literature.md` found no direct universal predecessor, with explicit access limits. The recovered axioms in `research/overnight-harmonic-framework.md` exclude direct matching-parameter substitution into the specified Lin frameworks, while leaving broader method overlap open. These findings do not establish novelty or first priority. No outside human peer review or proof-assistant verification has occurred.

The previous checkpoint was published at `4e07ef30e75e68a5d59dab3b890358d7d9bdfee9` and its Pages deployment succeeded. This checkpoint continues the authorized overnight campaign, with the same 08:00 Pacific hard search deadline. Numerical usage in these symbolic branches is zero; the optional diagnostic reservation was settled unused. New exploration is examining finite harmonic error constants and adaptive Randić trimming. No contacts, submissions, paid compute, new keys or profile changes occurred.
