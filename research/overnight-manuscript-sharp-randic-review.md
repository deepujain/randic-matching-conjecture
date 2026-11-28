# Exact manuscript audit: sharp unrestricted Randić theorem

Written 2026-11-28. **PASS at the manuscript hash below.** The integrated theorem and proof reproduce the accepted hub-credit argument without a mathematical change. The abstract, sharpness discussion, rank multiplier, and construction attribution have no blocking scope issue.

Reviewed artifact:

    manuscript.tex
    SHA-256 ecd8b2c3c27b02f2b83da91622d2dcc76441990019538deb5a9482e6dd0dd1a1

Accepted proof source used for comparison:

    research/overnight-randic-hub-credit.md
    SHA-256 0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a

Prior second independent proof audit:

    research/overnight-randic-hub-credit-second-review.md
    SHA-256 d25f3ee685b1881e9b1febec9312b61b65922e945623dc967e5aba6cd2753f39

## Scope

Only this review is written. The manuscript and mathematical source are unchanged. No numerical processes, searches, literature queries, scripts, core edits, compilation, publication, or new delegates were performed. Numerical/search usage **0 seconds**, queries **0**, seed none. The parent reported native compilation PASS; this review independently checks mathematical text and integration, not rendering or a compiler run. The configured project adapter is absent; no replacement instructions are created.

The reviewed boundary is the new sharp-Randić subsection, its abstract statement, the rank consequence in the following section, and nearby attribution. This is not a new full audit of the unrelated harmonic sections or earlier constant-one theorem.

## 1. Integrated proof against the accepted source

Theorem `sharpR` states the same unrestricted estimate

    R>=[3/2^(1/3)]F^(2/3)-O(F^(3/5))

with the same optimal leading coefficient. The following necessary ingredients survive integration:

- The hub set is defined using original degrees, with `H_0={u:d_u>B}` and `N` its complement.
- The retained matching has positive mass `f`, is supported inside `N`, and its used contribution remains separately bounded by `f^2/T`.
- The cross-denominator rise is at most `q_v/(2sqrt(Bd_v))`, with the cases `c_v=0` and isolates explicitly handled.
- The unused internal weight has the endpoint factor one-half and pays that rise, except for the displayed amount at most `f/sqrt(B)`. No used contribution is offered twice.
- The remaining hub-degree change is a termwise factor at least `sqrt(1-h/B)`, before using the bipartite bound `R_cross>=sqrt(c)`.
- The paid comparison explicitly states that matching mass is not transferred to the auxiliary cross graph.
- Low-degree retained support gives `T<=c/2+R sqrt(DB)` with correct once-counted internal edge volume.
- The choices `D=F^(2/5)` and `B=F^(4/5)` preserve all powers from the accepted source: `14/15`, `19/15`, `-4/15`, and `3/5`.
- The explicit threshold `F^(1/15)>=8C^2` establishes `f>=F/2>0`, `c>=F^(4/3)/(4C)>0`, and `delta<1` before division or square roots.
- Scalar optimization yields exactly `3/2^(1/3)` and relative error `O_C(F^(-1/15))`, hence absolute error `O_C(F^(3/5))`.
- Taking the fixed `C=3` makes the error constant universal; graphs outside the bounded-ratio class already exceed the leading coefficient.

The manuscript abbreviates the compact-interval argument. Its intended factors are the normalized matching mass `f/F` and the displayed relative-error factors, as is explicit in the preceding bounds. Those bounds give `f/F in [1/2,1]`, `xi in [0,1]`, and `delta in [0,1/1024]`; therefore the abbreviation does not create a mathematical gap.

The final sentence allowing bounded remaining `F` to be absorbed into the constant is valid. Nonempty graphs have `F>=1`, so on any fixed bounded interval one can enlarge the coefficient of `F^(3/5)` using `R>=0`. At `F=0` both powers vanish. This extension preserves an absolute constant over all finite graphs.

## 2. Abstract and sharpness

The abstract describes an asymptotic leading coefficient with the explicit error term. It does not claim the zero-error finite inequality `R>=(3/2^(1/3))F^(2/3)`. This matches the theorem and accepted source.

The integrated sharpness construction is the same single-sided matched complete-bipartite family. For positive even `t`, the `t` small-part vertices can be matched to the endpoints of `t/2` selected pairs in the large-part matching; the other large-part pairs remain. Thus `F=(t^3+t)/2`. The displayed original-degree formula

    R=t^3/[2(t+1)]+t sqrt(t^3)/sqrt(t+1)

is correct and has leading term `(3/2)t^2`, giving ratio `3/2^(1/3)`. The manuscript claims optimality only for the leading coefficient and does not infer a best remainder or classification.

## 3. Rank consequence

The previously established bridge is `r<=2F`. The sharp theorem gives, along `F->infinity`,

    R>=(3/2^(1/3)-o(1))F^(2/3).

Therefore

    limsup r/R^(3/2)
       <=2/(3/2^(1/3))^(3/2)
       =2^(3/2)/3^(3/2).

Along any rank-diverging sequence, `F` also diverges, so this is an unrestricted asymptotic rank assertion. Sequences with bounded `F` and diverging `R` have ratio tending to zero and do not enlarge the multiplier.

The next section's double-sided matched bipartite family is nonsingular, has `r=2F`, and has `R/F^(2/3)->3/2^(1/3)`. It consequently attains this rank ratio. The numerical multiplier is correct, and the manuscript expressly calls it asymptotic rather than replacing the sharp uniform finite multiplier 2.

## 4. Attribution and disposition

The sharpness paragraph says the construction operation is inherited from credited matched bipartite families and expressly disclaims new construction priority. The following section credits the double-sided pattern to Favaron, Mahéo and Saclé, while the literature section separately credits the single-sided matched bipartite construction and its index formula to the inspected Akbari et al. source. No new external lookup was performed for this review; the check is that integration preserves the accepted attribution and does not assert unverified priority.

**PASS.** No blocking correction or source edit is requested. This audit accepts the integrated unrestricted asymptotic Randić coefficient, stated error, sharp family, and sharp asymptotic rank multiplier at the exact reviewed hash. It does not certify historical novelty, a zero-error finite sharp coefficient, compiler output, or external human refereeing. Parent integration/publication remain separate. Numerical/search usage remains **0 seconds**, literature queries **0**.
