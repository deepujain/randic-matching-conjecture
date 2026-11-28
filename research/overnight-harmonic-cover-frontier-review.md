# Independent audit of the harmonic optimal-cover frontier

Written 2026-11-28. **Verdict: PASS at the exact source below.** The complementarity decomposition, Hall witnesses, cover-rigidity lemma, entire optimal-cover face and exact constrained-cover penalties are correct. The inherited harmonic-envelope obstruction is reproduced accurately and remains an obstruction to that comparison route. No mathematical correction is requested.

This is an independent symbolic audit, not formal verification, external human peer review, or a literature-priority assessment. It does not resolve the universal finite `31/8` inequality.

## Artifact and scope

Audited `overnight-harmonic-cover-frontier.md`, SHA-256:

`390cdc8bcaabba64ada4cc65b9249fdfc6a53e0286174b872c0127b6d4f48c26`.

The complete source was read. For the inherited scope and obstruction, I also directly read `overnight-harmonic-nonregular-envelope.md` and `overnight-harmonic-compressed-envelope.md`. The first supplies the same nonregular core and six-type harmonic calculation; the second supplies the two fixed-mass failures of proposed deletion/completion rules. Their source hashes are recorded in the audited note. Those prior comparison failures are not being presented as new results of this audit.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Optimal-cover decomposition and Hall witnesses

The stated primal-dual gap identity expands exactly: the vertex-load terms cancel the endpoint cover sum in the edge terms, leaving `sum y-sum z`. Feasibility makes all right-hand summands nonnegative. Pairing any optimal matching with the chosen optimal cover therefore saturates all vertices with positive cover value and permits positive matching weights only on cover-tight edges.

For the values `{0,1/2,1}`, feasibility excludes `Z,Z` and `Q,Z` edges. Among the remaining edge types, only `C,Z` and `Q,Q` have endpoint cover sum one. Thus every positive matching coefficient belongs to one of these two types. Every vertex of `Q` is saturated by edges within `Q`, giving fractional-perfect core mass `a/2`. Every vertex of `C` is saturated into `Z`, giving mass `b`. This proves `F=b+a/2` with no completeness, degree regularity or vertex-degree ordering assumption.

For every subset `S` of `C`, the total outgoing matching weight is `|S|`; each of its `Z` neighbors can receive at most one unit. Hence `|N_Z(S)|>=|S|`, proving the required Hall condition. An ordinary matching saturating `C` can replace those bipartite coefficients while the disjoint `Q` matching remains. Its protected support has exactly `a+2b=2F` vertices, including `b` distinct witnesses. The source correctly does not require private witnesses or rule out additional witness-to-hub edges. Empty parts cause no exception.

## 2. Rigidity from a strictly positive fractional perfect matching

A fractional perfect matching and the constant-half cover have equal objective `|V|/2`, so both are optimal. Pairing an arbitrary optimal cover with a matching positive on every edge forces `y_u+y_v=1` on every edge. On an odd cycle these equations force value one-half; connectedness propagates that value through the graph. This proves uniqueness among all nonnegative fractional covers, without imposing half-integrality on the competitor.

The graph `Q_n=(nK_2) join K_2` is connected and contains a triangle for every `n>=1`. The proposed weights are strictly positive, including the blade-pair coefficient `1-1/(2n)`. Each internal hub receives `1/2+2n/(4n)=1`; each blade receives `1-1/(2n)+2/(4n)=1`. Thus this specific positive fractional perfect matching proves the rigidity claim on `Q_n`.

## 3. Entire optimal-cover face of the enlarged obstruction

Adding `h,l` and a unit weight on `hl` yields a fractional perfect matching of `G_n`, of mass `n+2`. The stated half-core, one-hub, zero-leaf cover attains the same objective, proving exact `F=n+2`.

Pair any optimal cover with this one fixed optimal matching. Every edge of `Q_n` has positive weight and is tight, forcing all core values to one-half by the preceding edge equations. The positive `hl` edge forces `y_h+y_l=1`. Cross feasibility forces `y_h>=1/2`, while nonnegativity of `y_l` forces `y_h<=1`. Conversely, every parameter choice in that interval gives a feasible cover with objective `n+2`.

Consequently the displayed segment is the entire optimal-cover face, including covers that were not assumed half-integral or bounded above by one initially. Its only half-integral points correspond to `t=1/2` and `t=1`. The latter has fewer half-valued vertices, but it still leaves all core vertices, including `p,q`, at one-half. Original degrees of `p,q` are indeed `2n+2`. Thus optimizing the half-integral partition cannot expose these internal hubs as one-valued cover vertices at no dual cost.

## 4. Exact costs for forcing hidden hubs

With `y_p=1`, an optimal constrained cover may truncate `s=y_q` to `[0,1]`. Each blade pair must have combined value at least both one and `2(1-s)`. The lower envelope for the objective is therefore

    1+s+n max(1,2(1-s)).

For `s<=1/2` its slope is `1-2n<0`; for `s>=1/2` the slope is one. Its minimum is `n+3/2`, attained by setting every other core value to one-half. This is exactly one-half above the unconstrained optimum `n+1`.

When both internal hubs are fixed to one, each blade pair still requires value at least one, and assigning half values to all blades attains total `n+2`. This is exactly one above the original core optimum. No fractional matching quantity has been changed in this computation; these are constrained dual objective values.

In `G_n`, every cover pays at least one on `h,l`, independently of its core values. Both core constrained minima extend feasibly with `h=l=1/2`, so the lower bounds are attained in the full graph. They can also be attained with `h=1,l=0`. Therefore the exact penalties are `+1/2` and `+1`, as claimed. A later repartition using these covers must account for their objective exceeding the original optimum.

## 5. Inherited harmonic-envelope obstruction and its limits

The minimum-half partition has `a=2n+2`, `b=1`, `K=2n+1`, so `a=b+K`. It already has a complete core-to-external-hub join; no missing join assumption explains the obstruction.

The six edge types have original degrees: blades four; internal hubs `2n+2`; external hub `2n+3`; leaf one. Their contributions are respectively

    n/4,       4n/(n+3),       1/(2n+2),
    4n/(2n+7), 4/(4n+5),      1/(n+2).

These reproduce the displayed harmonic index. The inherited virtual degree-one envelope has the stated value, with expansions `H=n/4+6+O(1/n)` and `Phi_1=n/2+5/2+O(1/n)`. Their difference is exactly of the announced asymptotic form `-n/4+7/2+O(1/n)`.

This failure was already present in the nonregular-envelope source. The present note's additional conclusion is that no alternate optimal cover can change this core assignment to avoid it. It does not prove a failure of the finite `31/8` target: the actual harmonic index grows linearly in `n`, while that target has square-root growth. The two inherited fixed-F graph transformations are correctly cited as failures of unconditional deletion or completion comparisons; they do not preclude a paid transformation or a different lower envelope.

## Disposition

PASS. The note separates elementary supporting LP facts, the new explicit rigidity/face and constrained-cost calculations, the inherited envelope failure, and the unresolved universal target. It establishes a precise obstruction to optimal-cover-guided regularization, rather than a graph-theoretic counterexample to the desired harmonic inequality. No novelty, lowered universal threshold or full classification is certified. Source rehash and whitespace validation accompany handoff.
