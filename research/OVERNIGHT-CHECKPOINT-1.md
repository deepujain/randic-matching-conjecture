# Overnight checkpoint 1: general constant one

The reopened campaign produced a substantive strengthening of the earlier result. The analytical proof in CONSTANT-ONE.md establishes

    R >= nu_f^(2/3),       nu <= R^(3/2),       rank(A) <= 2R^(3/2)

for every finite simple graph. The coefficients one and two are sharp uniformly, by K₂. This proves the stronger suggested coefficient after Conjecture 9 in the inspected 2024 source, as a mathematical consequence of the proof; first-resolution status remains unconfirmed.

## What changed mathematically

The earlier proof bounded only the fractional-matching contribution. The new argument applies Cauchy separately to the matching weights and their complement, preserving both contributions. Constrained minimization gives a scalar bound. A classical order bound handles matching mass at most three, and an exact positive sum-of-squares identity handles larger mass. Review caught and closed a connected-source convention by explicitly extending the classical premise through component additivity.

The same split gives the independent asymptotic refinement

    R >= 1 + (3/2)nu_f^(2/3) - sqrt(1+3nu_f^(2/3)).

No optimal general asymptotic coefficient is claimed.

## Evidence accepted

- The constant-one reviewer independently checked cases, minimization, denominators and polynomial algebra: `research/overnight-constant-one.md`.
- A separate split reviewer found that the scalar bound alone fails at F=2,m=4, then independently verified the repaired proof with the classical small-mass premise: `research/overnight-split-review.md`.
- The extremal researcher independently derived the same complementary-weight strategy and checked the positivity certificate: `research/overnight-extremal.md`.
- The integrated Markdown and LaTeX were reread, artifact hashes recorded, and the component-extension clarification closed: `research/overnight-integrated-review.md`.
- A fresh-context referee reconstructed the proof without reading previous PASS reports and found no defect at the exact Markdown and manuscript hashes: `research/overnight-fresh-referee.md`.
- Exact verification enumerated 33,868 labeled simple graphs through order six, using rational rank, exact double-cover matching, and rational lower intervals for radicals. The exact SOS coefficients were also checked. Result: `data/constant-one-verification.json`. Finite enumeration is diagnostic, not the universal proof.
- The diagnostic received a separate algorithm review. Its equality counter was renamed to describe lower-endpoint equality precisely. Fixed witness certificates remain unchanged.
- The revised four-page manuscript compiled successfully in the desktop editor and exported with Tectonic without warnings. All four PDF pages and the updated visualization screenshot were inspected. Visual switching/count/mobile checks passed.

## Research branches and limits

The harmonic branch proved the mixed improvement nu_f²<=mH, and rejected the tempting harmonic exponent 2/3 by a published family with perfect matchings. This prevents spending the night pursuing a false analogue. See `research/overnight-harmonic.md`.

A focused literature pass for the strengthened result found no direct duplicate, but publisher access and broad-coverage gaps remain. See `research/overnight-constant-one-literature.md`. Agent checks are correlated; no external human peer review or proof-assistant verification is claimed.

Exploration continues on asymptotic coefficients and structural conditions where a sharp constant can be proved. Pending branch reports are not accepted claims of this checkpoint. A same-chat heartbeat is active every 30 minutes until the morning window. The hard search deadline is 16:00 UTC, 28 November (08:00 Pacific); final integration begins at 15:30 UTC.

No paid compute, new keys, contacts, submissions or profile changes occurred. This is a mathematical checkpoint during an active authorized campaign, not a declaration that novelty or publication readiness has been established.
