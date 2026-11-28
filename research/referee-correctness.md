# Skeptical mathematical referee report

Date: 27 November 2026. Reviewed directly: `manuscript.tex`, `FRACTIONAL-BOUND.md`, and `STRONGER-RESULT.md`. This is a fresh agent review, not human peer review, journal acceptance, or proof-assistant verification. Earlier agent verdicts were not taken as evidence that a proof step was valid.

## Recommendation

**Retain the mathematical result; do not submit the present draft as an established novel research paper.** I found no mathematical error in the main argument. The short weighted-edge inequality is substantive and checkable, and its stated consequence matches the literal weak conjecture in the inspected 2024 source. However, publication priority is a central unresolved condition, and the present paper underspecifies what contribution survives prior art. Rejecting it as meaningless generated prose would be unjustified; promoting it as a breakthrough would also be unjustified.

For a research journal my recommendation on the current evidence would be **major revision / not ready for acceptance**, rather than acceptance conditional only on copy editing. If a prior proof of the same matching inequality or conjecture resolution is found, the remaining rank observations and finite registry witnesses may warrant an expository note or reproducibility artifact rather than a new research article. No evidence presently supports an award-level or major general graph-theory breakthrough claim.

## Mathematical audit

1. **Weighted inequality: valid.** Put `w_uv=1/sqrt(d_u d_v)`. For a fractional matching `z`, Cauchy gives `(sum z)^2 <= (sum zw)(sum z/w)`. Feasibility ensures each `z_e<=1`, hence the first factor is at most R. AM-GM bounds the second by `sum_v d_v (sum_{e incident to v} z_e)/2 <= m`. All degrees are original graph degrees. Every used edge has positive endpoint degrees; isolated vertices cause no problem. The argument does not require `z` to be an extreme point or an optimal fractional matching.

2. **Integral matching consequence: valid.** An ordinary matching is a feasible weighting with mass equal to its size. Thus `nu^2 <= Rm`. This step uses no theorem about rank and no nearly-perfect-matching hypothesis.

3. **Rank consequence: valid, with an essential symmetry hypothesis already present.** A real symmetric rank-r matrix has some nonzero principal minor of order r: its characteristic-polynomial coefficient is the nonzero product of its r nonzero eigenvalues and the sum of those minors. A nonzero determinant term gives a permutation without fixed points because the adjacency diagonal is zero. Its disjoint cycles give edge weights one on two-cycles and one-half on longer cycles. Covered vertices have incident mass one; total mass is r/2. Applying the weighted lemma gives `r^2 <= 4Rm`. Cancellation among other determinant terms is irrelevant. This avoids the incorrect inequality `r<=2nu`, which fails for a triangle.

4. **Eliminating m: valid.** For `x_v=sqrt(d_v)`, Rayleigh gives `sum_edges sqrt(d_u d_v) <= m rho`. Edgewise Cauchy then gives `m<=R rho`. The trace identity gives `rho^2<=2m`. For m>0 these imply `m<=2R^2`. In a bipartite graph the paired eigenvalues give `rho^2<=m`, hence `m<=R^2`. The claimed universal and bipartite inequalities follow. The empty graph is correctly separated.

5. **Extremal family: valid.** In the graph obtained from `K_(a,b)` by matching both parts, direct block multiplication of the stated matrices gives `AC=(ab-1)I`. The off-diagonal block coefficient is `1+(ab-1)-ab=0`; the all-ones terms in each diagonal block cancel. Even positive a and b ensure the internal matchings exist. Its degree classes are b+1 and a+1, giving exactly the stated three-term R formula. At odd t, the substitutions `a=t^3-1`, `b=t-1` have even sizes and give the displayed expansion. Therefore `r~t^3` and `R~(3/2)t^2`; no exponent below 3/2 can work uniformly. This is a sharp exponent, not a sharp leading coefficient.

6. **Registry witness arithmetic: valid.** The one-part-matched family has Schur complement `-a J_b` and hence rank a+1. At (144,3), R is `18+18=36` and rank is 145, strictly exceeding 4R. At (168,8), the nonsingular family's R is `28/3+4/169+448/13=22216/507`, and `176-4R=368/507`. No smallest-witness claim follows.

As a small independent diagnostic, I enumerated every labeled simple graph of orders zero through five (1,100 graphs). Exact rational elimination supplied rank, and exact subset dynamic programming supplied matching number. The two mixed bounds and the stronger finite corrections below passed on all graphs; R was evaluated in floating point with a tolerance of 1e-9, so this check is not an exact radical certificate and does not prove a universal theorem. It used Python's standard library, took approximately 0.025 seconds, and used no stochastic seed. The symbolic audit above is the basis for accepting the proof.

## Issues that matter before submission

**1. Novelty is a blocking question.** A correct elementary consequence can be previously known. The manuscript's honest disclaimer does not replace a literature comparison. In particular, search both the named 2024 conjecture and equivalent inequalities `nu^2<=mR`, `nu<=sqrt(mR)`, bounds for fractional matching number, and adjacency rank versus fractional matching. A theorem can appear with a different parameter, notation, or rearrangement. Later published versions, citing papers, and related Randić inequalities need checking. This report does not certify absence of such work.

**2. State the real prospective contribution.** I directly reopened [Akbari et al., arXiv:2402.12884v2, Section 5](https://arxiv.org/html/2402.12884v2#S5). Its Conjecture 9 asks for an absolute positive constant in `R>=c nu^(2/3)`, and suggests the stronger value one. The proved general value `2^(-1/3)` addresses the former, not the latter. This is potentially more consequential than three machine-generated linear registry formulas. If priority survives checking, lead the paper with this precise relation to the conjecture. Do not imply a stronger conjecture or the best asymptotic constant has been settled.

**3. Use the strongest already cited finite inequality.** The cited Bollobás-Erdős bound, also reproduced in the 2024 paper's Section 2 remark, is equivalent to `m<=2R^2-R`. Combining it with the manuscript's mixed bounds immediately yields

```
nu^2 <= 2R^3-R^2,
r^2  <= 8R^3-4R^2.
```

These are strictly stronger for every nonempty graph than the pure-power statements. The current weaker formulas are correct, but the finite correction should be included or the choice to omit it explained. It changes neither the exponent obstruction nor the novelty problem. It does not prove the suggested general constant one.

**4. Separate known ingredients, minor extensions, and potentially new deductions.** The generalized windmill construction and its R formula are published. Adding a matching in the other part is an elementary nonsingularity modification; useful is not synonymous with publishably new. Fractional matching, determinant cycle covers, Schur complements, and the edge-count bound are established tools. The possible research contribution is their resulting inequalities and sharp-exponent statement, subject to priority checking. A large list of agents or verifier outputs cannot increase its mathematical novelty.

**5. Scope and packaging need revision.** The short manuscript lacks a developed related-work comparison, authorship, and a precise contribution statement. A repository URL is adequate for supplementary artifacts but the mathematical claims must remain self-contained. Registry IDs should be secondary evidence of application and tied to a fixed source snapshot. Independent agent agreement should stay in the methods/provenance material, never be described as external validation or peer review.

**6. Explain sharpness with care.** K2 establishes sharp uniform constants one and two within the stated bipartite matching and rank inequalities. The extremal sequence establishes the optimal exponent. Neither assertion establishes an asymptotically best constant for large graphs. The general rank constant is bounded below by two from K2 and above by `2sqrt(2)` from this proof; its exact value is not established. Uniform constants and asymptotic constants should never be conflated.

## Decision rule

Keep the exact proof and certificates regardless of publication outcome. Continue the paper only if a bounded, source-based novelty audit leaves an identifiable unclaimed theorem, especially the general matching-number consequence. If the main theorem is already known and no meaningful strengthening survives, label this an independently reproduced result, archive the note, and move to a different question. Do not spend more effort making the presentation look important before that decision.
