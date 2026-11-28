# Independent audit: average-degree core correction

Reviewed 2026-11-28. Verdict: **PASS** for the stated finite join-family theorem.

Exact source: `overnight-randic-core-correction.md`, SHA-256
`470f1875bcbe2b24eff1acd0d06b0b2f666cdd4b757ea6db000b6ecead765f22`.

For a fractional-perfect core `C` of order `n`, an arbitrary hub graph `J` of order `1<=b<=n`, and the complete join `G=C vee J`, the source proves `F=(n+b)/2` and its displayed finite lower bound. In particular a fixed bound on the core's average degree gives a uniform one-third correction within this family. No general-graph one-third remainder is inferred.

## Audit plan and scope

1. Construct and check the exact fractional perfect matching of the join.
2. Reconstruct internal weighted Cauchy and cross-edge Jensen using original degrees.
3. Check the scalar expansion, square completion, and the remaining cross-volume dichotomy with every constant.
4. Check small and extreme parameter regimes, the bounded-average specialization, and the sharpness claim's scope.

All four checks pass. Only this assigned review file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source or core edit, publication, commit, compilation, or delegation is used. The project adapter is absent; parent integration remains separate.

## Exact fractional matching mass

Let `z` be a fractional perfect matching of the core. Every core vertex receives internal load `1-b/n` after scaling `z` by that factor. Its `b` cross edges, each weighted `1/n`, provide the remaining load `b/n`. Each hub receives load `n/n=1`; no hub-internal matching weight is needed. All coefficients are nonnegative because `b<=n`.

Thus every vertex is saturated and the total mass is exactly

    (1-b/n)(n/2)+nb/n=(n+b)/2=N/2.

The vertex-capacity upper bound proves optimality. This construction remains valid at `b=n`, when all original core weights are scaled to zero. It needs neither an integral core matching nor a fractional perfect matching of the hub graph. A nonempty fractional-perfect core has no isolate, so `n>=2`, every core internal degree is at least one, and `q>=1`.

## Average-degree bounds reconstructed

The original degrees in the join are `b+r_i` on core vertices and `n+p_j` on hubs. Each is positive. The original core matching `z`, without the scaling used in the preceding existence proof, is itself a feasible used part of the core index in `G`. Those are separate applications; their weights are not being combined into an overcapacity matching.

AM-GM and exactly unit core loads yield

    T=sum z_ik sqrt((b+r_i)(b+r_k))
      <=(1/2)sum_i(b+r_i)=n(b+q)/2.

The weighted used index is at least `(n/2)^2/T`, so the entire core index is at least `n/[2(b+q)]`. The unused core index is nonnegative and may be dropped. This reasoning does not replace actual degrees by a maximum or assume regularity.

For each hub, Jensen applies to the convex positive function `x^(-1/2)`, with the average of `b+r_i` exactly `b+q`. Hence its cross-edge index is at least `n/sqrt((b+q)(n+p_j))`. Summing and using `p_j<=b-1` gives the source's lower envelope

    R>=n/[2(b+q)]+nb/sqrt((b+q)(N-1)).

Dropping the hub-internal contribution and replacing `N-1` by `N` both weaken the bound in the correct direction. All terms refer to the unchanged original join; no monotonicity claim about deleting and recomputing edges is needed.

## Scalar expansion and completion

Put `x=b+q>0`. The weakened envelope expands exactly as

    n/(2x)+nb/sqrt(xN)
      =N/(2x)+sqrt(Nx)-q sqrt(N/x)
          -b/(2x)-b^2/sqrt(xN).

Since `x>=b`, replacing the penultimate term by `-1/2` is valid. With `y=sqrt(x/N^(1/3))>0` and `w=1-1/y`,

    y+1/(2y^2)-3/2
      =(y-1)^2(2y+1)/(2y^2)
      =w^2(2y+1)/2>=w^2/2.

Also `-q sqrt(N/x)=-q N^(1/3)+q N^(1/3)w`. Therefore the remaining quadratic correction is bounded below by

    (N^(2/3)/2)w^2+q N^(1/3)w
      =(1/2)(N^(1/3)w+q)^2-q^2/2>=-q^2/2.

This proves equation (7) without restricting `x` to a neighborhood of an optimum. The sign of `w`, possible degree imbalance, and large `q` do not invalidate the square completion.

## Cross-volume dichotomy and constants

If `R>=(3/2)N^(2/3)`, the theorem follows immediately because every correction being subtracted is nonnegative. In the remaining strict case, `b<=n` gives `n>=N/2`, while `b>=1` and `q>=0` give `b+q<=(q+1)b`. The cross term alone therefore implies

    R>=nb/sqrt((b+q)N)
      >=sqrt(Nb)/(2sqrt(q+1)).

Combining with `R<(3/2)N^(2/3)` and squaring positive quantities yields `b<9(q+1)N^(1/3)`. Thus

    b^2/sqrt(xN)<=b^(3/2)/sqrt(N)<27(q+1)^(3/2).

The constants 9 and 27 and the powers of `N` are correct. Combining this with the scalar completion and the `1/2` loss gives precisely

    R>=(3/2)N^(2/3)-qN^(1/3)
         -q^2/2-27(q+1)^(3/2)-1/2.

The dichotomy covers equality in its first branch. The final nonstrict theorem is valid in both branches and at every allowed finite parameter value. No sufficiently-large threshold is hidden in the proof.

## Edge regimes and scope

The cases `b=1`, `b=n`, odd-order fractional-perfect cores, disconnected fractional-perfect cores, complete cores, independent hubs, and dense hub graphs satisfy every positivity and feasibility condition above. Large `q` can make the final lower bound weak or negative; that is a limitation of its strength, not a gap in the proof.

Since `F=N/2`, `(3/2)N^(2/3)=[3/2^(1/3)]F^(2/3)` exactly. Replacing `q<=Q` by `Q` only increases the nonnegative loss terms, proving the stated `C_Q` specialization. The theorem does not claim a constant independent of growing `Q`.

At `q<=1`, minimum internal degree one forces every core degree to equal one, so this subfamily consists of matching cores. The already accepted even-`t` matched `K_(t^3,t)` construction belongs to it and has deficit `t+1/8+O(1/t)`, with `N^(1/3)~t`. This verifies the limited assertion that coefficient one on `N^(1/3)=(2F)^(1/3)` cannot be lowered uniformly in that subfamily. No optimality for `q>1` is claimed. The cited family calculation was checked against `overnight-randic-remainder-frontier.md`, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.

No correction is required. The reviewed result covers complete joins with fractional-perfect cores and at most as many hubs as core vertices. It does not extend automatically to incomplete joins, satellites, cores without a fractional perfect matching, `b>n`, or arbitrary graphs. Historical novelty is unassessed. Any source change requires renewed exact-artifact review.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "core-correction audit 470f1875bcbe2b24eff1acd0d06b0b2f666cdd4b757ea6db000b6ecead765f22",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Exact matching mass, reciprocal estimates, scalar completion and finite cases reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned review written; no general extrapolation."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Stable source hash and explicit symbolic verification of every new bound."], "limits": ["No numerical or literature work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; bounded symbolic-only task followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Source and core untouched; own review path."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Hash-bound review delivered for parent integration."], "limits": ["No publication or core integration in this task."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or recovery action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Review identifies distinct roles of the exact join matching and the unscaled core weights in Cauchy."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical reasoning and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Finite family result, fixed-average dependence and general-graph limitations stated explicitly."], "limits": []}
  },
  "decision": "ready"
}
```
