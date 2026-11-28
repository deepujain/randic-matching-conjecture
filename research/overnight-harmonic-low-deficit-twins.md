# Exact low-degree boundary payment for protected harmonic twin deletion

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite deletion criterion and degree-four theorem, pending independent exact-artifact review.**

A false-twin module's exact harmonic deletion difference can be charged to a boundary of neighbors with degree smaller than the module degree. This proves an unconditional positive result for module degrees at most four, including every graph in either proposed low-deficit class. For degree at least five, the global hypotheses `H<=sqrt(8F)` and `H<=sqrt(8F)-3` are not resolved here. No low-deficit counterexample or universal finite `31/8` theorem is claimed.

## Scope, protected support and conclusions

Let G be a finite simple graph. Fix an optimal fractional matching of mass F with support W satisfying `|W|=2F`. Equivalently, every vertex in W is saturated and all other matching loads are zero; an extreme half-integral optimum supplies such a support. Keep this particular support fixed.

Let T be a set of m vertices outside W with identical open neighborhood S, where `|S|=k`, T is independent and `m>=k+1`. Deleting any vertex of T preserves the protected matching and therefore preserves F exactly. The same is true for any other vertex outside W. Harmonic indices below are recomputed after deletion.

For `k>=1`, put

    d_s=d_G(s),       r_s=d_s-m,       B_s=(d_s+k)(d_s+k-1),
    L_s={v in N(s) minus (S union T): 1<=d_G(v)<k},
    xi(d,e)=(k-e)(2d+k+e-1)/[(d+e)(d+e-1)],
    P_s=sum_(v in L_s) xi(d_s,d_G(v)).

All these denominators are positive because `d_s>=m>=k+1`. Every twin has the same deletion difference `Delta=H(G)-H(G-t)`, and

    Delta>=sum_(s in S) [2/B_s](k-P_s).                 (1)

Thus a nonnegative right side suffices for a same-F harmonic-nonincreasing twin deletion; a positive right side gives strict decrease.

There is a stronger low-degree conclusion:

> If `0<=k<=4`, some vertex outside the fixed protected support has a same-F induced deletion that does not increase H. For `k>=1`, a strictly decreasing deletion exists.

For k zero, a twin is isolated and deletion leaves H unchanged. For k one through four, the decreasing vertex can be chosen as an unprotected leaf if one exists, and otherwise as any twin in T. No change of protected support is used.

For arbitrary k, failure of a nonincreasing twin deletion implies the necessary boundary condition

    some s has P_s>k.

For `k>=2`, it in particular forces that hub to have more than

    k(d_s+1)/[3(k-1)]                                  (2)

neighbors outside `S union T` of degree smaller than k. These are local necessary conditions for failure, not consequences established from the global low-deficit hypotheses.

## Sources and actual work

Directly reread the reviewed obstruction source `overnight-harmonic-local-compression.md`, SHA-256 `958a078497c950f2553ec6fe4c0d19d803e9b06507e9fb5ffd4e514c83b071ff`, and its fixed protected-support framework. Its degree-five module obstruction is not repeated as a new result. The exact weighted boundary inequality and degree-at-most-four positive theorem below are reconstructed directly.

Only this assigned note was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, parameter search, source/core edit, compilation, publication, commit, contact or delegate was used. No historical novelty is assessed. Independent exact-artifact review remains necessary before promotion.

## 1. Exact recomputed deletion difference

Fix `t in T`. Each s in S loses exactly one degree; all other surviving vertex degrees are unchanged. The contribution of all edges between a fixed s and T changes by

    2m/(d_s+k)-2(m-1)/(d_s+k-1)
       =2(r_s+k)/B_s.

For an edge from s to `v outside S union T`, its harmonic increase is

    2/[(d_s+d_v)(d_s+d_v-1)].

For an edge `s u` inside S, both endpoint degrees fall by one, so its increase is

    4/[(d_s+d_u)(d_s+d_u-2)].

No other edge changes. Consequently the exact formula is

    Delta=sum_s 2(r_s+k)/B_s
      -sum_(sv, s in S, v outside S union T)
                          2/[(d_s+d_v)(d_s+d_v-1)]
      -sum_(su in E(S)) 4/[(d_s+d_u)(d_s+d_u-2)].       (3)

Crossing edges in the middle sum are counted once. Internal-S edges in the last sum are counted once with their double-degree change. The formula applies independently of the protected matching beyond its preservation under vertex deletion.

## 2. Only the lower-degree boundary can exceed baseline payment

Assign half the last-sum charge to each endpoint. Every neighbor in S has degree at least m, hence at least `k+1`. Its assigned endpoint charge is at most `2/B_s`, since

    (d_s+d_u)(d_s+d_u-2)
       >=(d_s+k+1)(d_s+k-1)>=B_s.

Every neighbor outside `S union T` with degree at least k also has its increase bounded by `2/B_s`. For a lower-degree neighbor with `e=d_v<k`, that same bound needs the exact additional factor

    B_s/[(d_s+e)(d_s+e-1)]-1=xi(d_s,e)>0.

There are exactly r_s nonmodule neighbors at s, including those in S. Charging the baseline `2/B_s` to each cancels the r_s portion of the positive term in (3), leaving k. This proves (1).

In particular, if every nonmodule neighbor of S has degree at least k, then every twin deletion strictly decreases H. More generally `P_s<=k` for all s suffices for nonincrease; one strict inequality gives strict decrease. Weighted compensation between different s is allowed by the sum in (1).

The function xi decreases as e increases on `1<=e<k`, because its equivalent form is `B_s/[(d_s+e)(d_s+e-1)]-1`. Its maximum is

    xi(d,1)=(k-1)(2d+k)/[d(d+1)]<3(k-1)/(d+1),

using `d>=k+1`. Thus if Delta is negative, (1) forces some `P_s>k`, and the number of that s's lower-degree boundary neighbors must satisfy (2). This implication is one-way; the boundary condition alone need not make deletion increase H.

## 3. Unprotected leaves are always safely deletable

Let v be any degree-one vertex outside W, with neighbor u of degree d. Removing v loses `2/(d+1)`. Every other edge at u increases by at most `2/[d(d+1)]`, since its other endpoint degree is at least one. There are d-1 such edges. Therefore

    H(G)-H(G-v)>=2/[d(d+1)]>0.                         (4)

This includes d one, where no surviving incident edge remains. The protected matching survives because v is outside W; monotonicity of fractional matching mass under vertex deletion then gives the same exact F.

If there is no unprotected leaf, every leaf adjacent to a vertex s lies in W. Since `|W|=2F` and all matching loads are at most one, all W vertices are saturated. A leaf in W uses weight one on its sole edge, so each s can have at most one leaf neighbor. This is a capacity statement for the fixed protected matching, not a free support change.

## 4. Proof for module degree at most four

If an unprotected leaf exists, use (4). Otherwise every s has at most one leaf neighbor. Let `d=d_s`, `r=r_s=d-m`. Among other low-degree neighbors, the largest penalty is at degree two. If r is zero, P_s is zero. If r is positive, `d>=k+2` and

    P_s<=xi(d,1)+(r-1)xi(d,2)
         <=xi(d,1)+(d-k-2)xi(d,2)                     (5)

for k at least three. This also covers absence of an actual leaf, since replacing one degree-two penalty by the larger degree-one penalty only weakens the bound. For k two, only leaf penalties can occur.

For k one, there are no lower-degree positive neighbors, so P_s is zero and (1) is strict.

For k two, `P_s<=xi(d,1)=2/d<2` when r is positive, and P_s is zero otherwise. Hence (1) is again strict.

For k three, `xi(d,1)=2(2d+3)/[d(d+1)]` and `xi(d,2)=2/(d+1)`. Equation (5) gives

    P_s<=[2d^2-6d+6]/[d(d+1)]<3,

because `3d(d+1)-(2d^2-6d+6)=d^2+9d-6>0` for `d>=5`.

For k four, `xi(d,1)=6(d+2)/[d(d+1)]` and `xi(d,2)=2(2d+5)/[(d+2)(d+1)]`. Equation (5) gives

    P_s<=[4d^3-8d^2-36d+24]/[d(d+1)(d+2)]<4,

because four times the denominator minus the numerator is `20d^2+44d-24>0` for `d>=6`.

Thus every s has `P_s<k` in all four positive cases. Equation (1) proves strict twin deletion, completing the asserted degree-four theorem. No global deficit hypothesis has been needed in this range.

## 5. What remains unresolved under low deficit

The reviewed degree-five construction shows that the unconditional range cannot be extended to every k: it has m at least six, a fixed protected optimal support, no useful support swap, and every same-F induced reduction increases H. Its H is linear in its protected arm count while `sqrt(8F)` is only square-root order. It therefore does not settle either proposed low-deficit hypothesis.

This note supplies no graph satisfying `H<=sqrt(8F)` or `H<=sqrt(8F)-3` and simultaneously violating every allowed deletion. It also does not prove that either global inequality forces the weighted local condition in (1) for k at least five. The missing bridge is an estimate relating the global harmonic deficit to the low-degree boundary penalties while preserving the exact chosen support and accounting for other edge contributions. Counting only module edges or calling the twins redundant does not supply that estimate.

For a concrete future audit, the exact formula (3) is a complete necessary-and-sufficient local test for a twin deletion; inequality (1) is a sufficient payment criterion, and (2) is a necessary boundary condition for failure. A proof using either low-deficit hypothesis would have to control these quantities or find a different safe outside vertex. This is the precise stopping boundary of the branch, rather than a finite-conjecture claim.

## Validation and limitations

Self-review checked recomputed degrees at one- and two-endpoint edges, every edge multiplicity, all denominators, weighted boundary factorization and monotonicity, fixed-support leaf capacity, all degree-two/three/four polynomial bounds, and the difference between a local module test and existence of some outside deletion. Isolated outside vertices can always be deleted without changing H or F. No universal finite `31/8` consequence, novelty assertion or low-deficit counterexample is claimed. Only this assigned note is delivered.
