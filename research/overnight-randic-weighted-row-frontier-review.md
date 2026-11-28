# Independent audit: weighted row concentration

Reviewed 2026-11-28. Verdict: **PASS**, with no required mathematical correction, for `overnight-randic-weighted-row-frontier.md`, exact SHA-256:

    f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb

The weighted Schur bound, positive-semidefinite complementary payment, top-k tail, every-hub count, normalization estimates, fixed-threshold constants, and projection sharpness examples are valid as finite statements under the source hypotheses. This verdict establishes no improved universal exponent, full-graph classification, or historical novelty.

## Scope and completed plan

1. Establish the exact-source boundary and read inherited paid inputs.
2. Reconstruct the weighted operator bound, support-size improvement, and complementary trace payment, including zero and partial loads.
3. Check every-row conversion, original-degree normalization, constants, and absorption.
4. Check equality and asymptotic projection examples, including restriction of a global optimum.
5. Recheck hashes and deliver only this review with a validated receipt.

All checks pass. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned report is written; no numerical or mathematical scripts, delegates, core/source edits, compilation, commits, or publication were used. Hashing and receipt validation are metadata work. The current project adapter is absent. The time budget is an upper bound, not a claimed duration.

The inherited joint input was read and hash-checked as `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`; the direct-row source was hash-checked as `9c459555ea3b28c82031cf80913cb55662fb0b68f15f79b3e4a0456b6eb12caf`. The new weighted argument was checked directly. The accepted paid input retains the simultaneous debts, so using its separate nonnegative consequences in one combined upper estimate causes no invalid cancellation.

## Weighted Schur bound and support size

For each positively loaded vertex, some retained edge of positive weight is incident to it. Its other endpoint also lies in `L subset N`, since `D<B`. Thus its original degree counts at least one internal neighbor in addition to its `c_v` cross neighbors. Since original degrees are integers and at most `D`, `c_v<=floor(D)-1`. Taking the maximum gives the source's `k<=max(0,floor(D)-1)`. This uses actual matching support, not merely the size of its load. When no positive-load vertex has a cross neighbor, `k=0` is consistent with positive retained mass elsewhere.

For `V=M diag(sqrt(ell))`, delete the zero-load columns. On the remaining coordinates `t_v=sqrt(ell_v)>0`, and direct multiplication gives

    [(V^T V)t]_v/t_v=sum_(u adjacent v) C_u.

Each such column has at most `k` adjacent rows. Since all `C_u` are nonnegative and `I` selects the `k` largest values, this is at most `sum_(u in I)C_u`. Similarity by the positive diagonal `diag(t)` therefore gives a nonnegative matrix with every row sum at most this quantity. Its spectral radius, which equals `||V||_2^2`, has the same upper bound. Irreducibility is unnecessary. Positive-load columns with no cross neighbor simply give zero rows and columns in the Gram matrix. If `V=0`, the conclusion is immediate.

Partial loads are preserved in this computation: neither `ell_v` nor `sqrt(ell_v)` is replaced by a support indicator.

## Complementary trace and top-k tail

The matrix

    P=MM^T-VV^T=M diag(1-ell_v)M^T

is positive semidefinite because `0<=ell_v<=1`. Its trace is exactly

    trace(P)=sum_v(1-ell_v)c_v
            =c-sum_u C_u=K.

Consequently `lambda_max(P)<=K`. The Rayleigh variational inequality gives `sigma^2<=||V||_2^2+K`. Subtracting from `c=K+sum_u C_u` yields

    sum_(u outside I) C_u<=c-sigma^2=g_sp.

This subtraction has the correct inequality direction. Adding `sum_(u outside I)(a_u-C_u)<=K` proves the second tail estimate. It does not assume loads are saturated or that selected rows form a rectangle. The spectral gap is nonnegative because `sigma^2<=||M||_F^2=c`.

If every row has degree at least `a>0`, outside volume is at least `a(h-k)`, proving `h<=k+(g_sp+K)/a`. With original threshold hubs and `h<=B/2`, every auxiliary row degree is greater than `B-h+1>=B/2`, so the source's bound with factor `2/B` follows. Every row outside `I`, including a row with no loaded neighbors, is included. When `k=h` the bound is immediate. When `h=0`, all cross quantities vanish. If `c=0` and `h<=B/2`, the threshold condition itself forces `h=0`.

For `c>0`, `R_B>=c/sigma` implies

    g_sp<=c(1-c/R_B^2)
         <=2sqrt(c)(R_B-sqrt(c)).

The last step is `1-(1+x)^(-2)<=2x` for `x>=0`. Combining it with the accepted paid gap proves (7) and then (8). For `c=0` the gap estimate is read directly as zero, avoiding division by zero.

## Original normalization and finite constants

Here `a_u` and `c_v` are auxiliary cross degrees; `d_u=a_u+p_u` is the original hub degree. The source's `X_tilde` is the inherited cross sum with denominator `sqrt(d_u c_v)`. Its row contribution is exactly `q_u sqrt(a_u/d_u)`. Thus the displayed exact normalization loss and both estimates in (9) are valid. The first uses `1-(1+x)^(-1/2)<=x/2`; the second uses `p_u/d_u<=h/B<1` and `1-sqrt(1-t)<=t`. Since `kappa>0` is a standing hypothesis, this latter domain is available. Combining the second estimate with the all-row count proves (10). The positive minimum row degree is needed only for conversion of outside volume into hub count.

Under the fixed-threshold hypotheses, coarse degree counting first gives `m<=18F^(4/3)` and `h/B<=36/M^2<1/2`. The cutoff range gives `A_0>=1/2`, while `kappa>=1/sqrt(2)`. Hence no improved hub bound is needed to justify these preliminaries.

The paid gap coefficient is exactly bounded by `2sqrt(18)sqrt(2)=12`, and the unloaded debt coefficient is `54^2*4=11664`. Adding the two and multiplying by `2/B` gives `23352/M`. Inserting `R_B<=3sqrt(2)F^(2/3)` into (10), with `a=B/2`, gives the explicit coefficient `2*(12+11664)*3=70056` multiplying `sqrt(2)E_0/M^2`. Thus (11) and (12) are correct.

The slack product-loss estimate then yields feedback `3*23352/M^2=70056/M^2`. Since `70056<400^2/2`, the coefficient is less than one-half throughout the stated `M>=400` range. Also `k<=D` and `D<=F^(1/2)sqrt(s)` on the permitted cutoff interval. The residual coefficient is therefore at most `3/sqrt(M)+2sqrt(M)+3/M<=5sqrt(M)`. This proves the source's coarse slack bound after absorption.

For the actual deficit, the source correctly retains `-E_0`, producing net coefficient `-(1-70056/M^2)`. It may be discarded only after verifying its sign. The resulting unconditional hub term is `3k/M`; the separate cost `2L_0` survives. Consequently the note does not establish a smaller universal error exponent merely from the improved hub projection.

## Projection sharpness and original-optimum restrictions

Take two disjoint `k` by `a` all-one blocks, with positive integer `k` and all column loads one. The Gram spectrum has largest eigenvalue `ka`; total cross volume is `2ka`; `K=0`; and every row has loaded volume `a`. Any top `k` rows leave volume `ka`, equal to `g_sp`. This proves exact coefficient-one sharpness of the first tail inequality as a matrix projection.

For even `a`, adding internal column pairs realizes those loads as a feasible retained matching with loaded original degree `k+1`. Taking `a` sufficiently large permits `D=k+1` and a threshold between `D` and `a` (also greater than `2k` if the standing `h/B<1` condition is desired). This ensures the row and column roles are the stated original threshold roles. The source explicitly does not assert that this first internal matching is the restriction of a global optimum.

The second example does realize such a restriction. With `k,a` even and `a>k`, choose `k` columns in each block as `k/2` complete internal pairs. Match each of the `k` hubs bijectively to those selected columns, then keep the internal pairs on the other `a-k` columns. This is a perfect matching, hence a global optimum by the order bound. Restriction to original degrees at most `D=k+1<a` removes exactly the hub-incident matching edges, leaving `a-k` loaded columns per block. Thus

    C_u=a-k, K=2k^2, g_sp=ka,
    sum_(u outside I)C_u=k(a-k),
    [outside loaded volume]/g_sp=1-k/a -> 1

as `a/k` grows. The original graph and its cross matrix have not been edited by this restriction. The asymptotic claim is therefore valid even under the original-optimum requirement, without asserting exact equality there.

Finally, a zero-load complete bipartite block plus a disjoint retained matching gives `k=0`, `g_sp=0`, and `K=c` for the cross matrix. Its full outside cross volume is `c`, proving the necessity of some unloaded-volume payment in the second tail inequality. It can be realized with low-degree columns and high-degree rows by choosing sufficiently many columns, while the separate matching supplies positive retained mass. This example is appropriately limited to the projection statement and does not claim small relative debt or near-leading behavior.

No correction is required. The new result is a finite weighted concentration and normalization estimate; it does not identify a complete bipartite subgraph, classify all vertices, improve the square-root surplus payment, or prove a new universal exponent.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "weighted row source audit f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Weighted Schur test, exact complementary trace, top-k tails, all-row normalization, constants and original-optimum examples reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned independent report written; finite claims kept separate from universal remainder improvement."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact source and dependency hashes checked; all new inequalities and examples verified symbolically."], "limits": ["No numerical, literature or compilation work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current canonical guidance read; symbolic-only no-delegation assignment followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own report path; source and manuscript untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-source verdict and replayable finite proof checks delivered for parent integration."], "limits": ["No publication, source repair or manuscript integration in this task."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or repair action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Distinguishes matrix equality from asymptotic sharpness under original-optimum restrictions, and hub payment from the surviving surplus cost."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical source identifiers and proof checks only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Finite PASS scope stated; no numerical, novelty, classification or universal-exponent claim added."], "limits": []}
  },
  "decision": "ready"
}
```
