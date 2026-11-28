# Independent audit: protected harmonic twins through degree four

Reviewed 2026-11-28. Verdict: **PASS**, with no required mathematical correction, for `overnight-harmonic-low-deficit-twins.md`, exact SHA-256:

    9279a411f500002ce983c6a652f2a0cb0b524fd36a4bbb2d90c982c8b2aeb61c

The exact deletion identity, weighted boundary criterion, necessary boundary count, safe unprotected-leaf deletion, fixed-support capacity argument, and degree-at-most-four theorem are valid under the stated hypotheses. The two global low-deficit hypotheses remain unresolved for `k>=5`.

## Scope and completed plan

1. Read the exact source and its cited obstruction, setting a read-only boundary around them and the core.
2. Recompute every affected edge type after deletion and verify counts and signs.
3. Check the weighted boundary reduction, leaf payment, and fixed protected matching.
4. Reconstruct all four positive-degree cases and verify the location of the cited degree-five obstruction.
5. Recheck the exact hash and deliver this review with a validated receipt.

All checks pass. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned report is written. No mathematical scripts, numerical process, delegates, core/source edits, compilation, commits, publication, or novelty assessment were used. Hashing and receipt validation are metadata work. The project adapter is absent. The time budget is a limit, not a claimed duration.

The cited obstruction `overnight-harmonic-local-compression.md` was read directly and hash-checked as `958a078497c950f2553ec6fe4c0d19d803e9b06507e9fb5ffd4e514c83b071ff`.

## Protected support and induced deletion

For a fractional matching, the sum of vertex loads is `2F`. If its support consists of `2F` vertices and each load is at most one, every supported vertex has load exactly one. Conversely, saturation on precisely that support gives its stated cardinality. An extreme half-integral optimum supplies such a support as stated. The argument thereafter keeps this particular matching fixed.

Every vertex outside `W` has zero matching load, so no positive-weight matching edge is removed by deleting it. The protected matching survives with mass `F`; vertex-deletion monotonicity gives the reverse bound, proving equality of the fractional matching numbers. This holds for a twin, an unprotected leaf elsewhere, or an isolated outside vertex. The proof never exchanges protected supports.

The false-twin assumptions give `N(t)=S`, `|S|=k`, no edges inside `T`, and exactly `m` neighbors in `T` for each `s in S`. In particular `d_s>=m>=k+1`, as used repeatedly. Vertices of `T` and `S` are disjoint.

## Exact recomputed deletion difference

Deleting `t in T` decreases the degree of each `s in S` by one, removes exactly its `k` incident edges, and leaves every other surviving vertex degree unchanged. The edge partition is exhaustive:

- For fixed `s`, all `m` old edges from `s` into `T` have degree sum `d_s+k`. After deletion the `m-1` surviving edges have sum `d_s+k-1`. Their net contribution to `Delta=H(G)-H(G-t)` is `2(r_s+k)/B_s`.
- For an edge from `s` to a vertex outside `S union T`, only the `s` degree falls. The surviving edge gains `2/[(d_s+d_v)(d_s+d_v-1)]`, which enters `Delta` negatively. These crossing edges are counted once.
- For an edge inside `S`, both degrees fall, so its gain is `4/[(d_s+d_u)(d_s+d_u-2)]`. It is counted once with that factor four.
- Every other edge is unchanged.

Thus source (3) is an exact identity, not a bound. All denominators are positive under the source's module-size assumption. Twin choice is immaterial because every twin has the same neighborhood and original degree.

## Boundary payment and its necessary count

Splitting each internal-`S` gain equally between its endpoints is valid. For the share assigned to `s`, the neighbor degree `d_u>=k+1` gives

    (d_s+d_u)(d_s+d_u-2)
      >=(d_s+k+1)(d_s+k-1)>=B_s.

The endpoint share is therefore at most `2/B_s`. An outside neighbor of degree at least `k` has its full gain bounded by the same quantity. For degree `e<k`, the exact multiplicative excess over this baseline is

    B_s/[(d_s+e)(d_s+e-1)]-1
      =(k-e)(2d_s+k+e-1)/[(d_s+e)(d_s+e-1)].

There are exactly `r_s=d_s-m` nonmodule neighbors at `s`, including neighbors within `S`. Paying their baselines cancels the `r_s` part of the positive module contribution. The remaining sum is precisely source (1). The inequality direction and double-endpoint multiplicity are correct. A nonnegative lower bound suffices for nonincrease, and a positive one gives strict decrease.

The excess decreases with `e`, since its equivalent reciprocal denominator increases. For `k>=2`, its maximum is

    xi(d,1)=(k-1)(2d+k)/[d(d+1)]
             <3(k-1)/(d+1),

where strictness uses `d>=k+1>k`. If twin deletion increases `H`, then `Delta<0`; its lower bound must be negative too, so some `P_s>k`. Bounding each positive penalty by that strict maximum yields more than `k(d_s+1)/[3(k-1)]` lower-degree boundary neighbors at that `s`. This is a necessary condition only, as the source states.

## Leaves and every low-degree case

For an unprotected leaf adjacent to a degree-`d` vertex, the removed contribution is `2/(d+1)`. Each of the other `d-1` edges there gains at most `2/[d(d+1)]`. Their total payment leaves at least `2/[d(d+1)]>0`, including `d=1`. No other edge changes. Matching mass is preserved because the deleted leaf is outside `W`.

If there is no unprotected leaf, every leaf lies in `W`. Its load is one, so its sole edge has matching weight one. Two leaf neighbors at the same vertex would exceed that vertex's unit capacity. Hence each `s` has at most one leaf neighbor, using the same fixed matching throughout.

For `r_s=0`, the boundary penalty is zero. For `r_s>0`, `d>=m+1>=k+2` and `r_s-1<=d-k-2`. For `k>=3`, every nonleaf lower-degree neighbor has penalty at most `xi(d,2)`. If an actual leaf is absent, allowing one hypothetical maximum penalty still weakens the estimate. Thus source (5) applies whether or not a leaf is present.

The individual cases check as follows:

- `k=0`: a twin is isolated; deletion preserves both `H` and `F`.
- `k=1`: no neighbor has positive degree below `k`; every `P_s=0<1`.
- `k=2`: only leaves contribute; at most one gives `P_s<=xi(d,1)=2/d<2` when `r_s>0`. Otherwise `P_s=0`.
- `k=3`: using `xi(d,1)=2(2d+3)/[d(d+1)]` and `xi(d,2)=2/(d+1)` gives numerator `2d^2-6d+6` over `d(d+1)`. The difference from three times its denominator is `d^2+9d-6>0` on `d>=5`.
- `k=4`: the bound has numerator `4d^3-8d^2-36d+24` over `d(d+1)(d+2)`. The difference from four times that denominator is `20d^2+44d-24>0` on `d>=6`.

Consequently every `P_s<k` for each positive case if the leaf branch has not already supplied a strict deletion. The sum in (1) is strictly positive because `S` is nonempty. This proves the claimed existence of a strict same-`F` deletion outside the fixed protected support for `1<=k<=4`. The theorem does not require a global deficit assumption in this range.

## Module location and unresolved range

The module-size condition `m>=k+1` is used at the correct places: positivity and size of neighbor degrees, endpoint payment for internal-`S` edges, the strict maximum-penalty estimate, and the bounds `d>=k+2` and `r_s-1<=d-k-2` in the positive-boundary case. It is not silently replaced by a statement about total graph order.

For the cited degree-five obstruction, distinguish total twins from twins outside the protected support. In its notation the graph has `K` total twins, of which five belong to `W`; its unprotected module therefore has `m=K-5`. To place that obstruction in the present hypothesis, choose `K>=11`, then `m>=6=k+1`, and choose its stated `r>=8(K+3)`. The unbounded family permits precisely this choice. The compact `K=6` witness alone would have only one unprotected twin and would not meet the present module-size condition; it is unnecessary for the source's existence claim. This parameter clarification does not require a change to the reviewed claim.

That family's protected arm contribution is linear in `r`, while `sqrt(8F)` has square-root growth. It establishes an unconditional degree-five obstruction, not a counterexample satisfying either proposed low-deficit inequality. The reviewed note neither proves that either global condition bounds the local penalties nor supplies a low-deficit counterexample for `k>=5`. This stopping boundary is accurate. No universal finite `31/8` statement follows from the current argument.

No required correction was found. This PASS applies to the exact source hash above and only to the finite claims and limitations stated there.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "harmonic protected twin audit 9279a411f500002ce983c6a652f2a0cb0b524fd36a4bbb2d90c982c8b2aeb61c",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Exact affected-edge identity, boundary factor, leaf payment, support capacity, all low-degree polynomial bounds and obstruction location reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned report written; k>=5 low-deficit cases explicitly left unresolved."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact source and obstruction hashes checked; all finite claims verified symbolically."], "limits": ["No numerical, literature or compilation work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; bounded symbolic-only no-delegation contract followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Unique review output; core and source untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-hash verdict and complete finite proof checks delivered for parent use."], "limits": ["No integration or publication in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or repair action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Clarifies total versus unprotected twin count and why local failure conditions do not resolve global low deficit."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and artifact identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Finite PASS kept separate from unresolved low-deficit and universal-conjecture claims."], "limits": []}
  },
  "decision": "ready"
}
```
