# Joint loaded incidences bound the actual hub-normalization loss

Written 2026-11-28. **Candidate finite joint-incidence lemmas, pending independent exact-artifact audit.** No new universal remainder exponent is promoted in this note.

The separate-envelope `8/15` barrier omits a finite compatibility relation. Retaining the unloaded cross volume as a debt, and quantitatively rounding the cross matrix using the same paid slack, bounds the number of hubs outside a loaded rectangle. The degree cap on loaded columns bounds its row side. This gives a joint bound on hub normalization and an improved conditional slack estimate.

All graph degrees and indices below are original. No graph is edited; a rectangle is only a comparison set. Numerical/search diagnostic usage **0 seconds**, queries **0**, seed none. One symbolic branch was pursued. Only this assigned note is written; no numerical process, parameter search, core/source edit, publication, commit, contact, or delegate is used. The 25-minute budget is a bound, not a claimed duration. Parent integration and independent audit remain separate; the project adapter is absent.

## Inputs, plan, and nonduplication boundary

Current sources read directly:

- Endpoint proof, `overnight-randic-endpoint-remainder.md`: `93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.
- Separate-envelope barrier, `overnight-randic-endpoint-barrier.md`: `04f5dc8dd3183045ee8063df32b3c239c69d1ff6e300ea51abab0d2520f690c8`.
- Original hub loss, `overnight-randic-hub-loss-frontier.md`: `d5ecd9fae626f444a01fec33d4682d29a933f3a06026161a263405a23cd0ef39`.
- Finite rectangle rounding, `overnight-randic-rectangle-stability.md`: `dcbbd6548eb74870721965f505653522caee5bbcbcac1179d7bf5de7d331e359`.
- Qualitative side sizes, `overnight-randic-rectangle-side-sizes.md`: `14d5a4aa6e4f65eb687b96541c3bec44e1fee3263a6f992b21c126075dcfc30d`.
- Sharp-sequence structure, `overnight-randic-sharp-stability.md`: `64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`.

Plan: retain the cross-load defect in the finite paid ledger; bound a loaded-column rectangle's error directly by that slack; use original degree thresholds to count all remaining hubs; substitute this joint bound before projecting to separate scalar costs. The qualitative side-size theorem supplies no rate and is not used as an inequality. This branch does not optimize the already exhausted scalar square-root payment or modify its coefficient.

## 1. Keep a cross-load defect that the scalar projection discarded

Use the accepted paid-ledger notation with `1<=D<B`:

    H={d>B}, N=V minus H, L={d<=D}, h=|H|,
    c=e(H,N), delta=h/B<1, eta=sqrt(D/B)<1,
    A_0=1-eta, kappa=sqrt(1-delta), L_0=sqrt(DB).

Let a feasible restriction of one original optimal matching have mass `f>0`, loads `ell_v`, and support in `L`. Put

    U=sum_e z_e/sqrt(d_ud_v), T=sum_e z_e sqrt(d_ud_v),
    S=sum_v ell_v d_N(v), W=sum_v ell_v d_v, Y=c+S,
    g=U-f^2/T>=0, J=W-2T>=0,
    C_load=sum_v ell_v d_H(v), K=c-C_load>=0.

Then `W=C_load+S`, hence the **exact** relation is

    2T=Y-(J+K).                                        (1)

In particular `J+K<Y`. This retains more information than `2T<=Y-J`.

Write `R_B` for the ordinary Randić index of the bipartite cross graph, and `Z` for the accepted nonnegative unused surplus. The paid comparison before replacing that auxiliary index by its minimum gives

    R>=A_0 U+kappa R_B+Z,
    Z>=S^2/(8L_0Y).                                   (2)

Let

    E_0=R+2kappa^2L_0
         -K_* A_0^(1/3)kappa^(2/3)f^(2/3),
    K_*=3/2^(1/3).

Repeat the accepted square completion with the additional nonnegative term `kappa(R_B-sqrt(c))` left in place. Using (1),

    U>=g+2f^2/[Y-(J+K)]
      >=g+2f^2/Y+2f^2(J+K)/Y^2.

Subtracting the same scalar minimum proves the simultaneous finite debt bound

    E_0>=A_0 g+2A_0 f^2(J+K)/Y^2
                      +kappa(R_B-sqrt(c)).            (3)

The omitted scalar-minimum gap and completed square are nonnegative. Therefore

    K<=E_0Y^2/(2A_0f^2),
    R_B-sqrt(c)<=E_0/kappa.                          (4)

Positive `f` implies `Y>0`. In the remaining rectangle argument assume also `c>0`; a later specialization proves it before use.

## 2. A loaded-column rectangle with an explicit finite error

Let `M` be the original cross matrix and `sigma` its largest singular value. The standard bipartite estimate gives `R_B>=c/sigma`. Thus, with `g_sp=c-sigma^2`,

    g_sp<=c[1-c/R_B^2]
         <=2sqrt(c)(R_B-sqrt(c))
         <=2sqrt(c)E_0/kappa.                         (5)

The middle inequality is `1-(1+t)^(-2)<=2t` for `t>=0`. Apply the accepted finite rounding lemma: some nonempty rectangle `I x J_0` has error

    Delta<=4g_sp<=8sqrt(c)E_0/kappa.

Restrict its columns to `J=J_0 intersect L`. Removing those rectangle entries increases symmetric-difference error by at most the number of original cross edges entering `N minus L`. That number is at most `K`, because loads vanish off `L`. More explicitly, among removed rectangle entries, actual edges become errors and missing edges cease to be errors. Therefore the new error `epsilon` satisfies the sharper finite bound

    epsilon<=Delta+K
      <=[8sqrt(c)/kappa+Y^2/(2A_0f^2)]E_0.            (6)

If `epsilon<c`, the restricted rectangle is nonempty. This conclusion follows from finite slack, spectral estimates, and actual original loads. It is not a polynomial rate inferred from qualitative rectangle stability.

## 3. Column degrees and outside rows bound every hub

Write `i=|I|,j=|J|`. Since `J subset L`, every such column has at most `D` actual cross neighbors. Consequently

    (i-D)j<=epsilon,       ij>=c-epsilon.

If `epsilon<c/2`, these imply

    i<=D(c-epsilon)/(c-2epsilon).                    (7)

Indeed, if `i<=D` the claim is immediate. Otherwise divide the first inequality by `ij`, use the second, and rearrange. In particular `epsilon<=c/3` gives `i<=2D`, without needing a lower matching-endpoint degree or a separate estimate of `j`.

For a hub `u`, write `a_u=d_N(u)` and `p_u=d_H(u)`. Since `d_u>B` and `p_u<=h-1`,

    a_u>B-h+1.

Every cross edge from `H minus I` is outside the rectangle and contributes to its error. If `B-h+1>0`, summing these rows gives

    h<=i+epsilon/(B-h+1).                            (8)

This includes the case `I=H`. Combining (7)-(8), whenever `epsilon<=c/3` and `h<=B/2`,

    h<=2D+2epsilon/B.                               (9)

This controls all threshold hubs, including rows outside the important rectangle. Those rows cannot be silently discarded; their original degree threshold forces enough actual cross incidences to pay for them in `epsilon`.

## 4. Consequence for the actual hub-normalization loss

Use the original-hub quantity

    X_tilde=sum_(uv in E(H,N))1/sqrt(d_u d_H(v)).

Rowwise, its contribution is `sqrt(a_u/d_u)` times that row's contribution to `R_B`. Since `p_u/d_u<=h/B<1` and `sqrt(1-t)>=1-t`,

    0<=R_B-X_tilde<= (h/B)R_B
       <=[2D/B+2epsilon/B^2]R_B                     (10)

under (9). This is a finite relation tying the actual normalization loss to loaded-column degree and the same slack controlling unused volume and spectral error. It is distinct from paying the entire loss out of hub-hub index; the known zero-cost counterexample to that assertion remains valid.

For the old endpoint scales `D=Theta(F^(1/3))`, `B=Theta(F^(11/15))`, assume explicitly `f=Theta(F)`, `Y=O(F^(4/3))`, `c=Theta(F^(4/3))`, `kappa,A_0` bounded away from zero, and `E_0=O(F^(8/15))`. Then (6) gives `epsilon=O(F^(6/5))=o(c)`. If the usual coarse count gives `h<=B/2`, (9) improves it to

    h=O(F^(1/3)+F^(7/15))=O(F^(7/15)).

Thus the putative `h=Theta(F^(3/5))` saturation cannot coexist with these finite paid-slack and loaded-column conditions. Moreover (2) gives `R_B=O(F^(2/3))` in the bounded-ratio class, so (10) bounds the normalization loss by `O(F^(2/5))`, smaller than the separately charged `F^(8/15)` hub envelope. This corollary lists its hypotheses explicitly; the following specialization verifies a useful finite version from elementary bounds.

## 5. Explicit finite absorption at B proportional to F^(2/3)

Fix absolute constants

    M_0=10^8,       C_inc=11712.

Suppose

    F>=M_0^30, R<=K_*F^(2/3),
    D=F^(1/3)s, 1<=s<=F^(1/6), B=M_0F^(2/3),
    ell=F-f<=F/M_0^2.                               (11)

The retained matching must genuinely satisfy these hypotheses; it is not supplied for free by this lemma. Then the following finite estimates hold:

    c>=F^(4/3)/12,
    epsilon<=C_inc F^(2/3)E_0<=c/3,
    h<=2D+(2C_inc/M_0)E_0,                           (12)
    E_0<=6ell F^(-1/3)
                      +10sqrt(M_0)F^(1/2)sqrt(s).    (13)

Here is a derivation with all smallness conditions verified.

First `m<=18F^(4/3)`, `f>=F/2`, `Y<=3m<=54F^(4/3)`, and `U<=R`. Hence

    Y>=2T>=2f^2/R>=F^(4/3)/6.

Also `eta<=M_0^(-1/2)F^(-1/12)<=M_0^(-3)` and `delta<=36/M_0^2<1/2`. Thus `A_0>=1/2`, `kappa>=1/sqrt(2)`. The paid ledger gives `Z<=R`, while `L_0<=sqrt(M_0)F^(7/12)`. Consequently

    S^2<=8L_0ZY<=1296sqrt(M_0)F^(31/12),
    S<=36M_0^(1/4)F^(31/24)<=F^(4/3)/12.

The final inequality uses `F^(1/24)>=M_0^(5/4)` and `M_0>=432`. Therefore `c=Y-S>=F^(4/3)/12>0` before spectral rounding is invoked. Also `c<=m<=18F^(4/3)`.

Equation (6) now gives `epsilon<=C_inc F^(2/3)E_0`: its two coefficients are at most 48 and 11664, respectively. The first is `8sqrt(18)sqrt(2)=48`; the second uses `Y<=54F^(4/3)`, `A_0>=1/2`, and `f>=F/2`.

Use the usual product-loss estimate, but initially with the coarse hub count only:

    E_0<=3ell F^(-1/3)
           +3F^(2/3)(eta+delta)+2L_0.

Under (11), this is at most `114F^(2/3)/M_0^2`: the loss, eta, delta, and additive terms contribute respectively `3/M_0^2`, `3/M_0^3`, `108/M_0^2`, and `2/M_0^2` in relative units. Thus

    epsilon/c<=12 C_inc*114/M_0^2<1/3.

The last rational comparison follows from `4104 C_inc<5000*12000<M_0^2`. Coarse counting also gives `h/B=delta<1/2`. Equations (9) and (6) now prove (12), with no circular use of the improved hub count.

Finally substitute this better count into the same slack upper bound:

    3F^(2/3)delta=3h/M_0
      <=6D/M_0+(6C_inc/M_0^2)E_0.

Since `6C_inc/M_0^2<=1/2`, absorb this last term to obtain

    E_0<=6ell F^(-1/3)+6F^(2/3)eta+4L_0+12D/M_0.

Here `F^(2/3)eta=F^(1/2)sqrt(s/M_0)`, `L_0=sqrt(M_0)F^(1/2)sqrt(s)`, and `D/M_0<=F^(1/2)sqrt(s)/M_0` over the stated range. Their coefficient is at most `10sqrt(M_0)`, proving (13).

This absorption uses genuine incidence compatibility absent from the separate scalar projection. The old worst-case hub envelope is not independently added to the square-root cost.

## 6. What is and is not established

New finite results are (3), the loaded spectral-rectangle bound (6), the all-hub count (7)-(9), the actual normalization estimate (10), and the conditional explicit absorption (11)-(13). They require independent exact-source review before use.

These estimates suggest a subsequent controlled restriction argument, but that is separate work. At `s` constant, (13) has scale `ell F^(-1/3)+O(F^(1/2))`; obtaining a universal `O(F^(1/2))` remainder would require maintaining total original matching loss `O(F^(5/6))` throughout a finite schedule and checking (11) at every step. The existing endpoint theorem supplies only `O(F^(13/15))` loss, so it cannot simply be inserted and renamed to claim that improvement.

One plausible new schedule would use `s_next=s^(2/3)`, for which the new forcing ratio `sqrt(s)/s_next=s_next^(-1/4)` is summable in reverse order. A square-root schedule would instead produce a constant forcing at each step and would not by itself give uniform growing-stage control. No completed recurrence theorem for this suggestion is asserted here.

No exponent below `8/15` is promoted, no qualitative stability rate is assumed, and no full-graph classification or novelty claim is made. Unlike the exhausted scalar-payment route, this branch obtains a finite joint estimate and stops at its explicit retained-mass continuation boundary.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "joint original-incidence and hub-normalization exploration",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Cross-load debt, finite spectral error, degree-capped rectangle count and conditional absorption derived symbolically."], "limits": ["Candidate lemmas await independent audit; universal improved exponent not claimed."]},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned note written; distinct incidence information retained."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Explicit finite hypotheses, constants, source identifiers and noncircular smallness checks."], "limits": ["No numerical or literature work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; bounded symbolic-only no-delegation contract respected."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own output path; existing reports and manuscript unchanged."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Finite joint lemma and exact continuation boundary delivered for parent consideration."], "limits": ["No integration or publication in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed mathematical route requiring recovery arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records missing cross-load debt and why a different schedule would be needed for the improved forcing."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["New finite claims separated from suggested unproved universal continuation and inherited inputs."], "limits": []}
  },
  "decision": "ready"
}
```
