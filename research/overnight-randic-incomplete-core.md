# A one-third Randić correction for bounded-defect incomplete core joins

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite theorem, pending independent exact-artifact review.** The bounded-average-degree core theorem extends to arbitrary cross patterns when each core vertex misses only a bounded number of hubs. The matching mass need not equal half the total order; an explicit feasible matching controls that discrepancy.

## Theorem and scope

Let `C` be a finite simple graph on `n` vertices with a fractional perfect matching and average internal degree at most `Q`, where `Q>=1`. Add `b` hub vertices, with `1<=b<=n`, and any simple graph on those hubs. Cross edges are arbitrary subject to every core vertex missing at most `d` hubs, where `d>=0` is a fixed integer. There are no other vertices or edges. Write

    N=n+b,    F=F(G),    K_*=3/2^(1/3),
    s=Q+d,    H_0=36(Q+1)+2d,
    C_0=s^2/2+H_0^(3/2)+1/2.

If `b>d`, then

    (N-d)/2<=F<=N/2,                                  (1)
    R>=K_*F^(2/3)-s(2F)^(1/3)-C_0-s d^(1/3).           (2)

If `b<=d`, then

    R>=K_*F^(2/3)-3s F^(1/3).                          (3)

Consequently, in the entire specified family,

    R>=K_*F^(2/3)-C_(Q,d)F^(1/3),                      (4)
    C_(Q,d)=3s+C_0+s d^(1/3).

All constants are explicit and independent of `n,b`, the maximum core degree, hub graph and cross pattern. No regularity, uniform cross degrees or private witnesses are assumed. In particular the missing-cross allowance is paid in the original graph; it is not implemented by silently completing the join or transferring its index. This is a family theorem, not a universal graph remainder theorem. Literature novelty is unassessed.

## Source and accounting

The directly reread starting family theorem is `overnight-randic-core-correction.md`, SHA-256 `470f1875bcbe2b24eff1acd0d06b0b2f666cdd4b757ea6db000b6ecead765f22`. Its independent review is `overnight-randic-core-correction-review.md`, SHA-256 `f615402062f0da4406462a7036600082e709d6cd0a976165e5cfcef62fe593af`.

The extension below reconstructs the relevant estimates directly rather than assuming complete-join matching mass. Only this note was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegate was used. Independent exact-artifact review and parent integration remain separate.

## 1. Original degrees and the actual fractional matching mass

Let `a_i` be the cross degree of core vertex `i`, `r_i` its degree within `C`, `k_j` the cross degree of hub `j`, and `p_j` its hub-internal degree. Then

    max(0,b-d)<=a_i<=b,
    d_i=a_i+r_i<=b+r_i,
    D_j=k_j+p_j<=n+b-1=N-1.

The unchanged fractional perfect matching of `C` is feasible in `G`, so `F>=n/2>=1`. The general vertex-load bound gives `F<=N/2`.

Suppose `b>d`. Set `alpha=(b-d)/n`, which lies in `(0,1]`. On each existing cross edge incident with core vertex `i`, put weight

    alpha/a_i=(b-d)/(n a_i).

Each core vertex receives exactly `alpha` cross load. Since `a_i>=b-d`, each edge has weight at most `1/n`; therefore every hub receives total load at most one. Scale an original fractional perfect matching of `C` by `1-alpha`, and give all hub-internal edges weight zero. Each core vertex then has total load one, and every hub has load at most one. The resulting feasible matching mass is

    (1-alpha)n/2+alpha n=(n+b-d)/2.

This proves (1). The weights need not saturate every hub, and equality `F=N/2` is not asserted.

The possible loss `d/2` cannot generally be removed: if `b>d`, leave `d` hubs isolated, join the remaining `b-d` hubs completely to the core, and add no hub-internal edges. Every core vertex misses exactly `d` hubs. The fractional-perfect core plus the remaining complete join has fractional matching mass `(N-d)/2` by the same uniform construction, and the isolated hubs contribute none. Thus the lower bound in (1) is exact for allowable instances. For `b<=d`, all cross edges are permitted to be absent, which is why that regime is treated separately.

## 2. Core and cross lower bounds without completing the join

Fix a fractional perfect matching `z` of `C`, of mass `n/2` and unit loads. Using the actual original core degrees,

    T=sum_(i l in E(C)) z_(i l) sqrt(d_i d_l)
       <=(1/2)sum_i d_i
       <=n(b+Q)/2.

Weighted reciprocal Cauchy therefore bounds its used original Randić contribution by `n/[2(b+Q)]`. The full core contribution is at least this much; other core weights are nonnegative. Maximum degrees and regularity are not used.

Assume now `b>d`. For an actual cross edge from core vertex `i`, its original weight is at least

    1/sqrt((b+r_i)(N-1)).

There are exactly `a_i` such edges at vertex `i`. Thus their total is at least

    sum_i a_i/sqrt((b+r_i)(N-1))
       >=(b-d)/sqrt(N-1) sum_i 1/sqrt(b+r_i)
       >=n(b-d)/sqrt((b+Q)(N-1)).

The last inequality is Jensen for the convex reciprocal square root followed by the average-degree cap. Hub-internal weights are nonnegative. The resulting original-graph envelope is

    R>=n/[2(b+Q)]+n(b-d)/sqrt((b+Q)(N-1))
      >=n/[2(b+Q)]+n(b-d)/sqrt((b+Q)N).                (5)

This explicitly loses only the allowance of `d` cross edges per core vertex relative to the corresponding complete-join lower expression. No missing edge is charged as if it existed, and no recomputed completed-graph degree is substituted for an original degree in the wrong direction.

## 3. Finite scalar payment for the missing-cross allowance

Put `x=b+Q`. Since `n=N-b` and `b/(2x)<=1/2`, equation (5) gives

    R>=N/(2x)+sqrt(Nx)-(Q+d)sqrt(N/x)
                           -1/2-b(b-d)/sqrt(xN).       (6)

The additional deficit `d sqrt(N/x)` is precisely the missing-cross allowance in this relaxation. For any `x>0` and `s>=0`, define `y=sqrt(x/N^(1/3))` and `w=1-1/y`. The exact identity

    y+1/(2y^2)-3/2=w^2(2y+1)/2>=w^2/2

and finite square completion yield

    N/(2x)+sqrt(Nx)-s sqrt(N/x)
       >=(3/2)N^(2/3)-s N^(1/3)-s^2/2.               (7)

Indeed the remaining terms are at least `N^(2/3)w^2/2+sN^(1/3)w>=-s^2/2`. This calculation is uniform even away from the natural hub scale and uses no asymptotic matching concentration.

## 4. Uniform bound for the remaining cross-volume term

If `R>=(3/2)N^(2/3)`, the desired finite N-bound below is immediate. Otherwise assume `R<(3/2)N^(2/3)`.

If `b>=2d`, then `b-d>=b/2`. Since `b<=n`, `n>=N/2`; since `b>=1`, `x=b+Q<=(Q+1)b`. The cross part of (5) consequently gives

    R>=sqrt(Nb)/[4sqrt(Q+1)].

The below-leading assumption then implies

    b<36(Q+1)N^(1/3).

This applies to every `b>=1` when `d=0`; its constants are deliberately coarser than the complete-join note's constants.

In the remaining case `d<b<2d`, we simply have `b<2d<=2d N^(1/3)`. Combining both cases gives `b<H_0N^(1/3)`, where `H_0=36(Q+1)+2d`. Therefore

    0<=b(b-d)/sqrt(xN)
       <=b^2/sqrt(xN)<=b^(3/2)/sqrt(N)<H_0^(3/2).      (8)

Equations (6)-(8), with `s=Q+d`, prove the finite bound

    R>=(3/2)N^(2/3)-s N^(1/3)-C_0                     (9)

throughout `b>d`; the already separated complementary class satisfies the same inequality.

## 5. Transfer to F and handle small hub sets

For `b>d`, the rigorously constructed matching in (1) gives `N<=2F+d`, while the general vertex-load bound gives `N>=2F`. Thus

    (3/2)N^(2/3)>=K_*F^(2/3),
    N^(1/3)<=(2F+d)^(1/3)<=(2F)^(1/3)+d^(1/3).

Substituting these inequalities in (9) proves (2). The fractional-power subadditivity inequality is used only on nonnegative arguments. No assertion that `F=N/2` occurs.

For `b<=d`, use the core lower bound alone. Let again `s=Q+d>0`. Since `b+Q<=s` and `F<=N/2<=n`,

    R>=n/[2(b+Q)]>=F/(2s).

Writing `u=F^(1/3)`, square completion gives

    F/(2s)-K_*F^(2/3)
       =F^(1/3)[u^2/(2s)-K_*u]
       >=-(K_*^2s/2)F^(1/3)
       >=-3sF^(1/3).

Here `K_*^2<6` follows exactly from `27<32`. This proves (3) even if every hub is isolated and no cross edge exists. This case is empty when `d=0`.

Finally `F>=1`, so the additive constant in (2) is at most that same constant times `F^(1/3)`. Since `2^(1/3)<3`, the stated coefficient `C_(Q,d)=3s+C_0+s d^(1/3)` covers both (2) and (3), proving (4).

## Boundary and validation

This rules out a deficit growing faster than `F^(1/3)` when both the core average-degree cap and the per-core missing-hub cap are fixed. The maximum core degree, individual hub cross degrees and hub internal graph remain arbitrary. The proof charges original missing-cross effects explicitly and controls the difference between matching mass and half the total order with a constructed feasible matching.

For `d=0`, it recovers the order of the accepted complete-join theorem, with deliberately worse constants. The known matched complete-bipartite sequence belongs to every class with `Q>=1,d>=0`, because the missing-edge condition is an upper allowance. It already requires order `F^(1/3)`, so the order cannot be improved uniformly within these families. No new obstruction or construction priority is claimed.

Growing `Q` or `d`, incomplete fractional-perfect core support, more hubs than core vertices, additional satellites, and arbitrary graphs are outside the uniform fixed-parameter conclusion. In particular the note does not lower the accepted universal `8/15` exponent or solve the joint weighted-incidence problem in general.

Self-review checked feasibility and mass of the actual cross weights, the `b=n,d=0` endpoint, isolated allowable hubs, the distinction between original and upper-bounding degrees, Jensen's direction, the precise missing-cross term, both scalar square completions, the small-hub regime, and all constants. Independent exact-source review is required before promotion. Only this assigned note is delivered.
