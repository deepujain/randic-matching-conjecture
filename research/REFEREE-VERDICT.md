# Critical assessment and publication decision

This assessment concerns the manuscript and its exported three-page PDF, reviewed on 27 November 2026. It combines a fresh [mathematical audit](referee-correctness.md), a separate [novelty audit](referee-novelty.md), and the lead's source checks. These are agent assessments, not external human peer review. Shared model ancestry and the lead's authorship limit their independence.

The subsequent [targeted audit](NOVELTY-AUDIT-DECISION.md) found additional specific prior art and records the final no-go decision for novelty promotion and a larger campaign. The dated assessment below is retained as the earlier checkpoint.

## Verdict

**Keep the mathematical note and certificates. Hold submission and claims of novelty. Do not expand the numerical search on this evidence.** The current draft has a coherent, checkable proof and is not reasonably dismissed as empty generated prose. It has not earned a claim of first discovery, broad impact, or award-level significance.

| Criterion | Finding | Consequence |
| --- | --- | --- |
| Correctness | Fresh symbolic audit found no defect in the weighted lemma, matching consequence, rank argument, or exponent construction | Retain the proof; this is not formal verification |
| Prior art | Generalized windmills, their index formulas, and the edge bound are published | Counterexample generation is a minor application, not the central novelty claim |
| Potential contribution | The general matching lower bound implies the literal positive-constant statement of the inspected 2024 Conjecture 9 | This is the strongest reason to retain the note, conditional on priority |
| Novelty | Bounded searches found no direct duplicate, but equivalent formulations and the forward citation trail remain incompletely covered | No first-ever or current-open-problem-resolution claim |
| Significance | A short elementary inequality could make a useful technical note if new; no practical application or broad methodological advance was demonstrated | Do not inflate the result or equate agent counts with research value |
| Presentation | Definitions and proofs are explicit; contribution positioning, related work, and authorship remain unfinished | Not submission-ready |

## What the work actually proves

With ordinary adjacency rank r, matching number nu, edge count m, and ordinary Randić index R, the argument establishes `nu^2 <= Rm` and `r^2 <= 4Rm`. The classical edge estimate then gives the power-3/2 bounds. An explicit family rules out smaller exponents. These are analytical statements, not extrapolations from computational examples.

The fresh review also noted that the stronger already cited Bollobás-Erdős inequality `m <= 2R^2-R` yields `nu^2 <= 2R^3-R^2` and `r^2 <= 8R^3-4R^2`. These finite refinements have now been incorporated into the manuscript and readable proof. They are deductions from cited prior art, not an independent novelty claim.

## Source comparison and limits

- [Akbari et al., 2024, Section 5](https://arxiv.org/html/2402.12884v2#S5) states the general existence of a positive constant in `R >= c nu^(2/3)` as Conjecture 9 and separately suggests c=1. Our proof supplies `c=2^(-1/3)` generally; it does not establish c=1 generally. Its nearly-perfect-matching theorem is a different, stronger bound on a restricted class. This comparison does not certify the conjecture's present status.
- [Liu et al., 2026](https://arxiv.org/abs/2607.23918) gives an upper bound on R for König-Egerváry graphs and a difference-maximization result. This is relevant neighboring work, not a duplicate of the lower bound by inequality direction alone.
- The novelty review found a classical triangle-free edge-bound citation that may broaden the current bipartite corollary. Direct retrieval of that PDF timed out, so the report marks it as a citation lead rather than a verified new extension. The current manuscript has not been expanded on the basis of a search snippet.

Searches were bounded and did not comprehensively cover MathSciNet, zbMATH, books, unindexed work, or all forward citations. Failure to locate a duplicate cannot establish novelty. No people were contacted and nothing was submitted.

## Pursue or discard

The next justified research step is a focused citation audit of the weighted lemma and the general matching consequence, followed by an external expert check if the user chooses to seek one. There is no reason to enumerate more examples violating a linear inequality already disproved.

If an earlier equivalent theorem is found and no meaningful strengthening remains, relabel this an independently reproduced result, preserve the repository, and move effort to a different problem. If priority survives qualified checking, rewrite the paper around the matching consequence and its precise relation to Conjecture 9. Until then, the publication decision is **hold**, not acceptance and not deletion.

## PDF delivery

The PDF was exported directly from the revised LaTeX source with Tectonic after successful built-in editor compilation. All three rendered pages were inspected. An overflowing command line was fixed and the PDF re-exported without compiler warnings. No theorem statement was changed merely to improve appearance.
