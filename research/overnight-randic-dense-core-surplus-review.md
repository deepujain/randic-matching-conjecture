# Independent audit: dense-core surplus payment

Reviewed 2026-11-28. Verdict: **PASS** for the exact surplus certificate, conditional join-family theorem, two sufficient regimes, and virtual-envelope obstruction.

Exact reviewed source: `overnight-randic-dense-core-surplus.md`, SHA-256
`9df31f6ad13b5c446ed8ec18c8336ecddc14e983a0ee24e6932c453f25855b44`.

The result is limited to the specified complete joins with fractional-perfect cores and `1<=b<=n`. Under its payment criterion, the finite one-third correction has an absolute constant independent of the average core degree. No unrestricted one-third theorem follows.

## Plan and scope

1. Reconstruct exact matching mass and the split of original used and unused core contributions.
2. Derive the exact `Phi_1+E Lambda` factorization and check reciprocal-sum directions.
3. Check both growing-average sufficient criteria and the absolute one-third constant.
4. Reconstruct the obstruction and distinguish envelope failure from failure of the claimed bound.

All four checks pass. Only this assigned review is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, commit, publication, compilation, or delegation is used. The project adapter is absent; parent integration remains separate.

The fixed input `overnight-randic-core-correction.md` was reread and its hash checked as `470f1875bcbe2b24eff1acd0d06b0b2f666cdd4b757ea6db000b6ecead765f22`. The new unused payment and its consequences are checked directly below.

## Exact mass and complete used/unused payment

Scaling a fractional perfect core matching by `1-b/n` and assigning `1/n` to every cross edge saturates every vertex of the join. Its mass is `(n-b)/2+b=N/2`, achieving the vertex-capacity upper bound. This remains valid at `b=n`, for odd fractional-perfect cores, and for arbitrary hub graphs.

For the separate core-index estimate, the unscaled original core matching is a feasible used part. AM-GM and its unit loads give geometric-degree sum at most `n(b+q)/2`. Weighted Cauchy gives used contribution at least `n/[2(b+q)]`.

Each original matching coefficient is in `[0,1]`, so all complementary coefficients are nonnegative. Their sum is `e(C)-n/2=E`. Every original core-edge denominator is at most `b+K`, giving unused contribution at least `E/(b+K)`. These are disjoint coefficient portions of the same original edge sum; no coefficient or payment is counted twice.

Jensen at each hub gives cross contribution at least `n/sqrt((b+q)(n+p_j))`. Adding the exact original hub-internal contribution proves the full finite bound (7) of the source without deletion, induced-index transfer, or maximum-degree assumptions beyond the explicit unused-edge floor.

## Exact virtual-envelope factorization

Subtracting the virtual expression `Phi_1` uses two exact differences. The core reciprocal loss is

    -(n/2)(q-1)/[(b+1)(b+q)]
      =-E/[(b+1)(b+q)].

The cross reciprocal-square-root loss is

    -n(q-1)P_H/[sqrt(b+1)sqrt(b+q)
                           (sqrt(b+1)+sqrt(b+q))],

which is `-2E P_H` divided by the same denominator. This verifies the factor two and every term of `Lambda(q)` exactly. Thus `R>=Phi_1+E Lambda(q)` is valid for all stated parameters. At `q=1`, `E=0` and no division by it is used. At fixed other scalar data, both negative terms increase toward zero as `q` increases, proving the asserted monotonicity of the formula without proposing a graph transformation.

For payment estimates the negative coefficient requires `P_H<=b/sqrt(n)`. For a lower bound on `Phi_1`, the positive cross contribution instead requires `P_H>=b/sqrt(N-1)`. The source consistently uses these in the correct directions.

## Sufficient payment regimes

For `q>=1`, replacing it by one in both negative terms gives the lower bound (10). Under `n>=b^3`, each negative term is at most `1/b^2`. If also `b>=4` and `K<=b^2/4`, then `b+K<=b^2/2`, so the positive term is at least `2/b^2`. This proves the first sufficient regime, including its endpoint inequalities.

It genuinely includes nonregular cores of unbounded average degree. Disjoint cliques of two distinct orders near `b^2/4`, with maximum clique order at most `floor(b^2/4)+1` and sufficiently many components, have fractional perfect matchings, meet the degree and size conditions, and have average degree comparable to `b^2`. Odd clique orders cause no problem: uniform edge weight `1/(k-1)` saturates each vertex of `K_k` for `k>=2`.

For the second criterion, the denominator bound on the square-root sum gives (11). Under `n>=b^3`, its bracket is at most `1/b+2/b=3/b`. Therefore `b+q>=3(b+K)/b` makes that lower bound nonnegative. This condition need not have realizations for every small parameter tuple; no such claim is made. It is a correct sufficient criterion and can permit `K` much larger than `b^2` with sufficiently large average degree.

## Absolute one-third correction

When the payment succeeds, `R>=Phi_1` yields exactly the earlier average-degree scalar envelope with the virtual value `q=1`. It is valid for either parity of `n` because it is only a scalar expression with original hub degrees fixed.

With `x=b+1`, its expansion has the losses `-1/2` and `-b^2/sqrt(xN)`. The identity in the source bounds the scalar excess by a quadratic in `w=1-1/y`; completing that square subtracts a further `1/2`. If `R<(3/2)N^(2/3)`, the cross bound forces `b<18N^(1/3)` and hence

    b^2/sqrt(xN)<18^(3/2)=54sqrt(2).

Combining the two half-unit losses with this last bound gives exactly `1+54sqrt(2)`. The complementary regime, including equality at its boundary, already exceeds the leading expression. Since `F=N/2`, the leading coefficient is exactly `K_*=3/2^(1/3)` and `N^(1/3)=(2F)^(1/3)`. The bound is finite, with no sufficiently-large hypothesis hidden in the payment theorem.

The known matching-core family `n=t^3,b=t` satisfies the first payment regime for large even `t` and has deficit asymptotic to `(2F)^(1/3)`. Thus coefficient one and the one-third order cannot be uniformly improved within this conditional class. This limited sharpness claim does not assert optimality for every denser subfamily.

## Obstruction reconstructed

For `C_k=(kK_2) join K_2`, the core has `n=2k+2`, `e(C_k)=5k+1`, `q=(5k+1)/(k+1)`, and `K=2k+1`. With one external hub the graph is `(kK_2) join K_3`, has original blade degree four and three hub-like degrees `2k+2`, and has fractional perfect matching mass `(2k+3)/2`.

The `k` blade edges contribute `k/4`, the `6k` blade-to-hub edges contribute `3k/sqrt(2k+2)`, and the three hub edges contribute `3/(2k+2)`. The virtual expression is `(k+1)/2+sqrt(k+1)`, as stated.

For `k>=256`, the source's rational inequalities bound the positive cross term by `3k/16` and the final hub term by `1/2`. Subtracting the virtual core term leaves a value strictly below `-k/16`, even before using its negative virtual cross term. Hence the failure of `R>=Phi_1` is rigorous and unbounded. It does not contradict the paid criterion, which is not asserted for these parameters, or the accepted bounded-average theorem, whose proof never required this envelope. Its actual index grows linearly in `k`, well above the sharp leading scale `F^(2/3)`.

No correction is required. The result supplies a precise conditional payment mechanism and growing-average family, with a counterexample only to an unconditional virtual replacement. No general-graph extrapolation or historical novelty is certified. A source change requires renewed hash-bound review.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "dense-core-surplus audit 9df31f6ad13b5c446ed8ec18c8336ecddc14e983a0ee24e6932c453f25855b44",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Complete coefficient split, exact surplus factorization, sufficient regimes, constants and obstruction reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned review written; no universal extrapolation."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Stable source hash and symbolic checks of every new step."], "limits": ["No numerical or literature work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance and bounded symbolic-only task followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own review path; candidate and core unchanged."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-source verdict delivered for parent integration."], "limits": ["No publication in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or recovery action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Review isolates upper versus lower hub reciprocal bounds and the exact unused-credit role."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Conditional family bound, envelope obstruction and unresolved general theorem separated."], "limits": []}
  },
  "decision": "ready"
}
```
