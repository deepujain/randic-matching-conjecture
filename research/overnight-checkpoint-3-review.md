# Exact-artifact audit: checkpoint 3

Outcome: **PASS** for the integrated mathematical statements and proofs
in the two artifacts below. Both files were read in full after the lead
declared them stable.

Accepted SHA-256 snapshots:

- `manuscript.tex`:
  `4675cde327c35ad3fbebddf8db0df3ecbfef1c6d4254959c47397c50273e42e6`
- `HARMONIC-BOUND.md`:
  `cb1f42f4e14f4ca59d97e819b9738c0afb72d8e1fd4696fba0f58d7647039354`

The manuscript was initially read in full at SHA-256
`1cfd3448ba78c6ce79f78cf9b0b388e1c404470ec1ce9fb0788880418e4e2488`.
The lead then reflowed only the concavity endpoint paragraph to fix an
overfull line. I read back the changed paragraph, its preceding hypotheses,
and its following calculation; the accepted hash above includes that
expository reflow. No formula or hypothesis changed.

The detailed independent reconstruction of the new proof is recorded in
`overnight-harmonic-remainder-review.md`. Its corrected source snapshot is
`f8e8591e16677023a7e48fcbd9f28d843604b8bc7b8a89c6e0219f22be7794c9`.
The only source-audit scope clarification was resolved before integration:
the finite formula using denominators F-3H explicitly requires a nonempty
graph, in addition to F >= 9H/2. Both integrated files preserve this.

## New harmonic proof

The integration correctly retains the following logical chain, with
original graph degrees throughout:

1. The degree-prefix charge gives the ceiling bound and implies at most
   3H vertices have degree above 3H. Isolates, empty graphs, and prefixes
   reaching the full order are addressed.
2. Zeroing matching weights at the high-degree set loses at most 3H mass.
   The retained mass P is supported inside the low-degree set, and the
   full original harmonic contribution there is y.
3. The effective count w = sum min(1,d_u/(2P)) bounds the reciprocal
   Cauchy factor by e(B)+Pw, because every retained load is at most one
   and total retained load is 2P. The resulting product bound is
   wy >= P-3Hy^2/P.
4. The concavity/endpoints calculation pays twice the effective count
   up to epsilon = 18H^2/P, assuming P > 0 and 2P >= 3H. The cross
   edges counted here are disjoint from E(B).
5. Nonnegative squaring and (y+2w)^2 >= 8wy yield the finite inequality
   8F <= H^2+60H^3/P+324H^4/P^2+24H.
6. For the only nontrivial large-H branch, H >= 200 and F > H^2/8
   imply P > (11/100)H^2, establishing every denominator and scale
   hypothesis before use. The rational constants produce
   8F < (H+285)^2. The ceiling bound handles H < 200.

No inequality direction, denominator, omitted component, or lost
coefficient was introduced in transferring this proof to either artifact.
The source's explicit finite theorem H >= sqrt(8F)-285 is correctly
stated as 2sqrt(2F)-285 in the manuscript and 2sqrt(2)sqrt(F)-285 in
the Markdown note. The abstract's O(1) form follows from this finite bound.

The proof also works for any feasible fractional mass, so the use of
the rank-certificate mass r/2 is legitimate. Alternatively the explicit
maximum-mass theorem together with r <= 2F gives the same rank result
directly. The direction is H >= sqrt(8F)-285 >= 2sqrt(r)-285.

## Sharpness and retained claims

The single-sided matched join with a=4b^2 has a perfect matching and
H=4b+O(1), F=2b^2+b/2, giving H/sqrt(F) -> 2sqrt(2). The both-parts
matched join with the same parameters is nonsingular by the displayed
block inverse, has r=a+b, and gives H/sqrt(r) -> 2. These establish the
optimal leading coefficients and do not establish a finite zero-error
bound. Both artifacts make that distinction and attribute the construction
patterns to prior literature. Constant 285 is explicitly unoptimized.

The manuscript's earlier Randić material remains logically compatible:
R >= F^(2/3), the asymptotic lower coefficient 3/2, and the unresolved
optimal asymptotic coefficient are stated separately. It does not
incorporate or claim the failed induced-index budget from the exploratory
Randić branch. The matching/rank bridge uses r <= 2F, not the false
general inequality r <= 2nu. The complementary-weight algebra and
sum-of-squares identity retain their previously audited forms; the
displayed substitution factor in the B(F,m) comparison was also checked
again algebraically in this pass.

## Scope of acceptance

This accepts the mathematical content at the exact hashes above. This
assignment did not compile LaTeX, inspect the exported PDF, rerun numerical
diagnostics, search literature, or publish anything. The lead owns compile,
PDF layout/export verification, and publication. No numerical/search budget
was used. This independent agent review is neither outside human refereeing
nor formal verification, and it does not certify novelty or priority.

Both artifacts continue to state that publication priority is unconfirmed.
Finite graph diagnostics are explicitly separated from the symbolic
harmonic proof. No additional mathematical correction is requested.
