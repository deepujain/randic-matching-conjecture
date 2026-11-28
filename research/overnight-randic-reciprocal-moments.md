# Aggregate matching exception paid by its Cauchy gap and a stated surplus fraction

Written 2026-11-28. **Candidate finite lemmas, pending independent exact-source review.** The actual-neighbor exception admits an aggregate additive bound using original cross weights, the exact matching Cauchy gap, and an explicit fraction of the same positive surplus. No assertion that every hub has degree comparable to F is needed. The residual matching contribution retains its full leading scalar coefficient.

This note does not complete a restriction schedule or prove a new universal remainder exponent. The original matching loss must still be counted. Historical novelty is unassessed.

## Sources and finite contract

The accepted matching-exception identity is `overnight-randic-matching-exception-frontier.md`, SHA-256 `b82265aa4c95e344ba7adc42d2d9ba67d76da4369866470b4f5ed9bde51fd229`. The accepted weighted top-row input is `overnight-randic-weighted-row-frontier.md`, SHA-256 `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`. The paid original hub and spectral inequality is `overnight-randic-top-hub-payment.md`, SHA-256 `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`. The new exception argument below does not require the weighted-row lemma; that accepted input remains available when the resulting debts are converted to hub-count estimates.

All degrees are original. Fix `H={d>B}`, `N=V minus H` and a feasible fractional matching z of mass `f>0` supported on degrees at most `1<=D<B`. It may be a literal restriction of one original optimum; the lemma itself needs only feasibility. Write

    ell_v=sum_(e incident v)z_e in [0,1],
    c_v=d_H(v), q_v=d_N(v), d_v=c_v+q_v,
    U=sum_e z_e/sqrt(d_ud_v),
    T_m=sum_e z_e sqrt(d_ud_v), tau=T_m/f>0,
    g=U-f^2/T_m>=0, eta=sqrt(D/B),
    r=tau^2/(8D)>0.

There is no conflict between this matching moment `T_m` and a multiplier used to choose the hub threshold. Choose any real `Q>=1`. Define the actual original cross index and old surplus by

    R_X=sum_(uv cross)1/sqrt(d_ud_v),
    Z=sum_(v in N:d_v>0)
       q_v^2/[2sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))^2].

Use exactly the accepted source's alpha, lambda and epsilon:

    alpha_v=2sqrt(c_v)/(sqrt(d_v)+sqrt(c_v)),
    lambda_v=(1/c_v)sum_(u in H adjacent v)1/sqrt(d_u),
    epsilon=(1/2)sum_v ell_v/sqrt(d_v)
                    [(1-alpha_v)/sqrt(B)+alpha_v lambda_v].

At `c_v=0`, alpha and lambda are zero; isolates are omitted. A positive load implies an internal neighbor, so `q_v>=1` whenever `ell_v>0`. Put

    epsilon_0=R_X/(2r)+fQ/[sqrt(B)r^(3/2)],
    rho=8/r+1/Q.

The finite aggregate conclusion is

    epsilon<=4eta g+epsilon_0+rho Z.                 (1)

This is a paid bound, not an assertion that epsilon itself is uniformly at most epsilon_0. When it is used, the remaining surplus is `(1-rho)Z`, explicitly reduced.

## 1. Low original degrees are paid by the exact matching gap

For each positive matching edge put `x_e=sqrt(d_ud_v)`. The exact identity

    g=sum_e z_e (x_e-tau)^2/(tau^2 x_e)              (2)

follows from `sum z_e=f` and `sum z_ex_e=f tau`. If an edge has an endpoint of degree at most `2r`, then

    x_e<=sqrt(2rD)=tau/2.

On these edges `(x_e-tau)^2/tau^2>=1/4`; hence their total used index is at most `4g`.

The old exception on any edge is its used index times

    [sqrt(d_u)+sqrt(d_v)]/(2sqrt(B))<=eta.

The new exception is no larger endpoint by endpoint. Even when just one endpoint has low original degree, its contribution is bounded by the entire old exception of that edge. Therefore all epsilon contributions at vertices with `d_v<=2r` total at most `4eta g`. Edges with two low endpoints are included once in the used-index bound and their two endpoint contributions already form that edge's exception. There is no missing factor two.

## 2. Small cross degree and large original degree spend a stated surplus fraction

Consider loaded vertices with `d_v>2r` and `c_v<r`. They have `q_v>d_v/2`. Bounding their new exception by the old exception gives, with `Z_v` denoting the exact summand of Z,

    epsilon_v/Z_v
      <=ell_v (sqrt(d_v)+sqrt(c_v))^2/q_v^2
      <=16ell_v/d_v<8/r.                           (3)

Thus their aggregate cost is at most `(8/r)Z`.

This is an upper bound obtained by spending part of Z, not a second nonnegative credit. The unused endpoint remainders from the accepted identity are still nonnegative and are not needed.

## 3. Large cross degree uses actual cross weights

At each remaining loaded vertex with `c_v>=r`, split the exception exactly into its alpha-lambda component and its `(1-alpha)` component.

The actual cross contribution at v is

    R_(X,v)=c_v lambda_v/sqrt(d_v).

Since `ell_v<=1` and `alpha_v<=1`, its alpha-lambda exception component is at most `R_(X,v)/(2r)`. Summing gives `R_X/(2r)`. This is an aggregate use of actual reciprocal hub degrees. No pointwise estimate on those degrees, qualitative rectangle approximation or unproved moment rate enters.

For the other component there is the exact identity, at positive load,

    ell_v(1-alpha_v)/(2sqrt(Bd_v))=(ell_v/q_v)Z_v.  (4)

For `q_v>Q` it costs at most `Z_v/Q`. For `q_v<=Q`, use `1-alpha_v<=q_v/d_v` and `d_v>=c_v>=r` to bound it by

    ell_v Q/[2sqrt(B)r^(3/2)].

Since `sum ell_v=2f`, these latter contributions total at most `fQ/[sqrt(B)r^(3/2)]`. Adding the three disjoint vertex classes proves (1), with the slightly relaxed surplus coefficient `8/r+1/Q`. Keeping their separate Z subtotals can only improve it.

## 4. Adjusted remainder and debt certificate with full leading coefficient

Suppose now `c=e(H,N)>0`, and retain the top-hub source's original quantities

    Y=c+S, S=sum_v ell_v q_v,
    K=c-sum_v ell_v c_v>=0,
    J=sum_v ell_v d_v-2T_m>=0,
    Y-(J+K)=2T_m>0,
    L_0=sqrt(DB), beta=1-rho,
    lambda_H=sqrt(c/[c+2e(H)]),
    g_sp=c-sigma^2,
    P=(e(H)/sqrt(c)-R_HH)_+.

Assume explicitly

    4eta<=1, rho<1.                                (5)

The accepted exact exception identity and original hub payment give

    R+epsilon_0+P
      >=f^2/T_m+(1-4eta)g+sqrt(c)+beta Z
                                      +lambda_H g_sp/(2sqrt(c)).

The old surplus estimate remains `Z>=S^2/(8L_0Y)` but its available coefficient is now beta. As `sqrt(c)>=sqrt(Y)-S/sqrt(Y)`, completing the square gives

    sqrt(c)+beta Z>=sqrt(Y)-2L_0/beta.              (6)

Also

    f^2/T_m>=2f^2/Y+2f^2(J+K)/Y^2,
    min_(Y>0)[2f^2/Y+sqrt(Y)]=K_*f^(2/3),
    K_*=3/2^(1/3).

Consequently the adjusted slack

    E_new=R+epsilon_0+P+2L_0/beta-K_*f^(2/3)

satisfies the finite simultaneous debt bound

    E_new>=(1-4eta)g+2f^2(J+K)/Y^2
                                +lambda_H g_sp/(2sqrt(c))>=0. (7)

The leading retained-mass term has coefficient one. The gap term absorbed the additive exception; multiplying all of U by `1-4eta` would unnecessarily lose this fact. If `4eta=1`, its nonnegative gap debt is zero, while the other debts remain valid. For estimates dividing by that gap coefficient, strict inequality is additionally required.

This certificate pays hub-internal credit only once through P. The weighted-row input can be used with the debts in (7), with its stated original matching and row hypotheses verified separately. In particular it must use E_new rather than assuming the old definition of slack is unchanged.

## 5. Explicit near-leading scales and remaining matching-loss boundary

For a concrete uniform specialization assume

    F>=1, R<=K_*F^(2/3)<3F^(2/3), f>=F/2,
    D=d_0F^(1/3), B=T_0F^(3/5), d_0,T_0>0,
    Q=4.

Used Cauchy and `U<=R` imply `tau>=f/R>=F^(1/3)/6`. Therefore

    r>=F^(1/3)/(288d_0),
    epsilon_0<=432d_0 F^(1/3)
          +4(288d_0)^(3/2)T_0^(-1/2)F^(1/5),
    rho<=2304d_0 F^(-1/3)+1/4.

If `F^(1/3)>=9216d_0`, then `rho<=1/2`, and if also
`4sqrt(d_0/T_0)F^(-2/15)<=1`, (5) holds. Thus (7) gives

    K_*f^(2/3)-R
      <=epsilon_0+P+4sqrt(d_0T_0)F^(7/15).          (8)

For example, the independently accepted lower-threshold graph cap `P<=P_*F^(2/5)` can be inserted when its own old-state hypotheses have been verified. For the original optimum, with `ell=F-f`, one has

    K_*(F^(2/3)-f^(2/3))<=2ell F^(-1/3)

under `f>=F/2`. Therefore the full deficit bound adds `2ell F^(-1/3)` to the right side of (8). The previous `ell=O(F^(5/6))` retained state still permits an `O(F^(1/2))` term. One cannot report a new universal exponent from (8) alone or delete the already lost mass.

For a future finite schedule, the same calculation is uniform at `D=F^(1/3)s`, `1<=s<=F^(1/5)`, with fixed `B=T_0F^(3/5)`:

    r>=F^(1/3)/(288s),
    epsilon_0<=432s F^(1/3)
               +4(288s)^(3/2)T_0^(-1/2)F^(1/5).

Both terms are at most a fixed constant times `F^(7/15)sqrt(s)` on this range. Sufficient uniform finite positivity conditions follow by substituting the maximal s into `r>=32` and `4eta<=1`. An initial original-degree cutoff `F^(8/15)` has raw lost mass at most `36F^(4/5)` from `m<=18F^(4/3)`. These are inputs for a possible new schedule, not a completed induction: every prior loss, prefix positivity condition, tail condition, graph cap and accumulated constant still requires proof.

## Verdict and work receipt

The finite candidate is the aggregate payment (1) and adjusted certificate (7), with explicit scale specialization (8). It removes the old relative matching-exception loss from the retained scalar leading factor by paying with an exact Cauchy-gap component and a declared portion of the same surplus. It proves no unqualified raw bound on epsilon and no new universal graph theorem in this note.

Only this owned note was written. Numerical/search diagnostic usage zero seconds, literature queries zero, seed none. No delegates, core edits, manuscript edits, compilation, commit or publication. Canonical live guidance and shared engineering/quality contracts were read in this continuation; no matching graph-research adapter is present. Applied principles: preserve exact interfaces and original degrees, pay all consumed surplus explicitly, prove the rejection boundary from cumulative matching loss, and deliver a bounded replayable symbolic artifact. Independent exact-source review is required before any promotion. Historical novelty and external peer review are separate.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "finite aggregate reciprocal-moment matching-exception certificate",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Exact Cauchy-gap identity, exhaustive endpoint split, original cross index and adjusted surplus square derived."],"limits":["Independent exact-source audit pending."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned finite symbolic note written."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Every payment has an explicit coefficient and hypotheses; accepted exact-source dependencies named."],"limits":["No universal schedule or historical priority claim."]},
    "policy_compliance": {"status":"pass","evidence":["No numerics, queries, delegates, core edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Single owned output; continuation schedule assigned elsewhere."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Finite hypotheses, conclusions and remaining original-loss boundary supplied to integrator."],"limits":["Independent audit and integration remain separate."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed proof or recovery action in this task."]},
    "learning_quality": {"status":"pass","evidence":["Additive gap payment preserves full scalar leading term, while surplus spending changes completion cost explicitly."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Public mathematical content and exact artifact hashes only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Raw epsilon, paid exception, retained mass and original mass clearly separated."],"limits":[]}
  },
  "decision": "ready"
}
```
