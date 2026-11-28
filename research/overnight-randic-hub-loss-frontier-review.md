# Independent audit of the original hub-volume alternative

Written 2026-11-28. **Verdict: PASS for the exact artifact below.** The original-degree hub-volume bound, its relaxed additive-loss consequence, its paid finite certificate, and the exact obstruction are correct. No mathematical correction is requested.

This is an independent symbolic audit, not formal verification, external human peer review, or literature-priority assessment. In particular it establishes no improvement to the `8/15` remainder exponent and no universal one-third remainder.

## Artifact and boundary

Audited `overnight-randic-hub-loss-frontier.md`, SHA-256:

`d5ecd9fae626f444a01fec33d4682d29a933f3a06026161a263405a23cd0ef39`.

Read the complete source and directly reread the original paid hub-credit source, SHA-256 `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`. The retained-surplus source, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`, was reread in the immediately preceding assigned endpoint audit. Its surplus and matching-load inequalities are the dependencies in the source's equation (5); the arbitrary-subset estimates (1)-(4) are reconstructed below without that dependency.

Only this review was written. Numerical/search and diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, core edit, compilation, commit, publication, contact or delegation was performed.

## 1. Arbitrary-subset cross and internal hub estimates

For any vertex subset `H`, its cross biadjacency matrix `M` has squared Frobenius norm `c`. The stated vectors have squared norms `sum_H d_u=c+2k` and `sum_N c_v=c`. Consequently

    sum_cross sqrt(d_u c_v)
       <=||M|| sqrt(c+2k)sqrt(c)<=c sqrt(c+2k).

For `c>0`, reciprocal Cauchy on the `c` edge terms gives `X_tilde>=c^2/[c sqrt(c+2k)]=c/sqrt(c+2k)`. Vertices with zero cross degree do not create a denominator in an edge sum. Original hub degrees are retained throughout; no bipartite matching or original-index transfer is asserted.

On internal hub edges,

    sum_HH sqrt(d_u d_v)
       <=(1/2)sum_HH(d_u+d_v)
       =(1/2)sum_H p_u d_u=V_H/2.

For `k>0`, `V_H>0`, and reciprocal Cauchy yields exactly `R_HH>=2k^2/V_H`. Thus equation (3) is valid when both counts are positive, with the separately stated zero cases covering the rest.

The definition `v=V_H/(c+2k)` is a degree-weighted average of `p_u`; hence `0<=v<=(h-1)_+`. In the positive case set `y=sqrt(1+2k/c)` and `z=1-1/y`. Direct substitution gives

    2k^2/V_H=c(y-1/y)^2/(2v)
              =cz^2(y+1)^2/(2v)>=2cz^2/v.

Here `v>0` automatically follows from `k>0`. The cross lower bound is `sqrt(c)(1-z)`. Completing the square gives

    sqrt(c)z-2cz^2/v
       =v/8-(2c/v)(z-v/(4sqrt(c)))^2<=v/8.

This proves equation (4), including its constant. If `k=0<c`, then `V_H=v=0` and the cross bound alone gives `sqrt(c)`. If `c=0`, the right side is nonpositive and nonnegativity suffices. If both vanish, all terms are zero. No hidden `h/B` or degree-threshold hypothesis enters these arbitrary-subset results.

## 2. Paid ledger and closed certificate

For the original-degree threshold partition, the earlier exact endpoint payment leaves

    V-Gamma>=Z-epsilon,
    epsilon<=sqrt(D/B)U.

Restoring the actual internal hub contribution gives precisely `R>=(1-eta)U+X_tilde+R_HH+Z`. This is the source's stronger starting ledger before dropping `R_HH` or introducing the old relative factor. No used matching coefficient is offered again as unused payment.

Feasibility and original support give `U>=f^2/T`, `2T<=Y=c+S`, and `Z>=S^2/(8sqrt(DB)Y)`, with `Y>0` because `f>0`. Thus substitution of the relaxed hub bound gives

    R+v/8>=2(1-eta)f^2/Y+sqrt(c)+S^2/(8sqrt(DB)Y).

Writing `t=S/sqrt(Y)` and using `sqrt(Y)-sqrt(c)<=t`, the last two terms are at least

    sqrt(Y)-t+t^2/(8sqrt(DB))
       >=sqrt(Y)-2sqrt(DB).

This square completion remains valid for `c=0`. Minimizing the resulting `2(1-eta)f^2/Y+sqrt(Y)` over positive `Y` produces `K_*(1-eta)^(1/3)f^(2/3)` with `K_*=3/2^(1/3)`. Equation (6) and its replacement of `v` by `(h-1)_+` follow in the correct direction. The required factors are exactly `1<=D<B` and positive retained mass; no condition `h/B<1` has been smuggled in.

## 3. Count-only cost comparison

The graph's original degree sum gives `h<=2m/B`. Conditional on the explicitly stated bounded-ratio edge estimate and on already having the requisite retained matching, the relaxed hub error is at most order `F^(4/3-b)`. At `D` proportional to `F^(1/3)`, the square-root-volume term has exponent `1/6+b/2`. Equating them yields `b=7/9`, both costs then having exponent `5/9`. The relative credit exponent is `2/3+(1/3-7/9)/2=4/9`.

These are upper-bound costs of that particular coarse specialization. They are not a lower-bound obstruction to every use of the stronger volume-sensitive expression. The source explicitly preserves this distinction and explicitly does not supply the retained matching without paying its loss. Since `5/9>8/15`, no exponent improvement follows.

## 4. Exact obstruction and asymptotic sharpness

For even `t>=2`, the two matched parts have sizes `t^3` and `t`, and their respective internal perfect matchings provide a perfect matching of the whole graph. Matching loads also imply `F<=|V|/2`, so `F=(t^3+t)/2` exactly. The original core and hub degrees are `t+1` and `t^3+t-1`. This `H` can even be selected by an original-degree threshold strictly between those two degrees.

There are `c=t^4` cross edges with `c_v=t`, giving exactly the two displayed hub credits. The expansions follow by applying the binomial expansion to `1+t^(-2)-t^(-3)`:

    X_tilde=t^2-1/2+1/(2t)+O(t^(-2)),
    R_HH=1/(2t)+O(t^(-2)).

Thus their sum minus `sqrt(c)=t^2` tends to `-1/2`. The total index counts precisely the core matching, cross edges and hub clique. Its first two contributions are respectively asymptotic to `t^2/2` and `t^2`, while the clique is smaller. Therefore `R~(3/2)t^2~K_*F^(2/3)`. This is a counterexample inside the sharp leading regime, rather than merely an unrelated finite failure.

At `t=2`, the exact sum is `8sqrt(2)/3+1/9`. Being less than `4` is equivalent to `24sqrt(2)<35`, and squaring the positive sides gives `1152<1225`. This certifies the explicit obstruction without a decimal or numerical experiment.

All hubs in the sequence have `p_u=t-1`, so `v=t-1`. Both estimates in the volume-sensitive equation (3) are equalities: the cross matrix is complete bipartite with equal degrees on each side, and the internal hub edge denominators are constant. This confirms that the relaxation to `v/8` can discard substantial information. The example disproves full zero-cost payment by hub-hub edges, and does not disprove an order-one-third universal remainder.

## Disposition

PASS for the recorded source. The arbitrary-subset bounds handle every zero case; the finite certificate retains the original payment ledger and actual matching losses; and the finite and asymptotic counterexamples are exact at their stated strength. The discussion of weighted exceptional cross edges is correctly left as an unproved direction. No novelty, optimal-error, classification or new quantitative exceptional-edge claim is certified. Source rehash and whitespace validation accompany handoff.
