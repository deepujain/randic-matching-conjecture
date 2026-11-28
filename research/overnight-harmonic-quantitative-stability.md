# Quantitative stability and an explicit asymptotic error rate

Written 2026-11-28. This symbolic note proves the following candidate quantitative theorem, pending independent exact-artifact review:

> For every finite simple graph with maximum fractional matching mass
>
>     F>=16*10000^4,
>
> its ordinary harmonic index satisfies
>
>     H>=sqrt(8F)-31/8-200 F^(-1/4).                 (1)

The constants and threshold are coarse. This is an explicit error rate, not a proof of the finite universal `31/8` inequality. The argument below starts with the independently reviewed greedy certificate, rather than assuming the conclusion of the candidate sharp-asymptotic note.

## Scope, plan, and sources

Only this research note is written. No numerical processes, searches, literature queries, scripts, core edits, commits, publication, or new delegates are used. Diagnostic usage **0 seconds**, queries **0**, seed none. The parent owns independent audit and promotion. The matching project adapter is absent; no replacement instructions are created.

The plan is: extract explicit leading-scale bounds; turn the full weighted core inequality into numerical stability inequalities; charge individual reciprocal degrees without a good/bad cutoff; derive a finite error bound and eliminate the greedy count. Each step is proved symbolically below. No numerical calculation or asymptotic assertion is used as verification.

Inputs read directly:

- `overnight-harmonic-degree-dichotomy.md`, SHA-256 `971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`, independently reviewed PASS. Its exact finite greedy certificate is the substantive accepted input.
- `overnight-harmonic-effective-cross-volume.md`, SHA-256 `5ebd4063ecac0518df8eda10cd4bbf308abca2349e673250beb58acd626ea215`, remains a candidate pending separate audit. Its proposed asymptotic conclusion is not an assumption here; the weighted and external inequalities are restated and checked.

## 1. Accepted greedy certificate and exact weighted inputs

For a graph on at least five vertices, select maximum-current-degree vertices into `A` until

    b=|A|>=5,    Delta(G[B])<=b^2-4b,   B=V\A.

For terminal `b>=6`, every selected original degree is at least `L=b^2-6b+6`. All degrees below are original unless explicitly labeled internal. Let `P` be the mass of an optimal fractional matching retained after zeroing its weights on edges meeting `A`, and let `ell_v` be its loads in `B`. Write

    m=e(B),   E=m-P>=0,   F-b<=P<=F.

The reviewed greedy certificate, for `b>=100`, is

    H>=alpha F+2b-K-b alpha,                        (2)
    alpha=1/(b+1)-4b/L^2>0,
    K=(7b^2-3b)/(2L).

The following convenient bounds follow immediately for `b>=100`:

    L>=(47/50)b^2,
    4b/L^2<=5/b^3,
    1-2/b<=b alpha<=1,    K<4.                     (3)

For the lower bound on `b alpha`, use `b/(b+1)>=1-1/b` and `4b^2/L^2<=5/b^2<=1/b`. For the upper bound on `K`, use `K< (7/2)(50/47)=175/47<4`.

When `P>0`, define

    w=(1/(2P))sum_{v in B}ell_v d_A(v),   0<=w<=b.

The used/unused fractional edge split yields

    H_B>=P/[1+w+E/P]+E/(b+Delta),                  (4)
    H_B>=P/(b+1).                                  (5)

Indeed weighted Cauchy has reciprocal factor at most `m+Pw`; unused coefficients sum to `E` and each has harmonic weight at least `1/(b+Delta)`. For (5), replace `w` by `b`, subtract `P/(b+1)`, and bound the correction below by

    E[1/(b+Delta)-1/(b+1)^2]>=0.

The external charge, retaining individual hub degrees, is

    H_ext>=2b-2b sum_{u in A}1/d_u
          -sum_{uv in E(A)}K_0(d_u,d_v)
          -4m sum_{u in A}1/d_u^2,                 (6)
    K_0(x,y)=2/x+2/y-2/(x+y).

At hub `u`, expand `1/(d_u+d_v)>=1/d_u-d_v/d_u^2` on cross edges, using `sum_{v in N(u) intersect B}d_v<=b d_u+2m`; then add actual internal-hub contributions. The result is (6). Monotonicity of `K_0` in each degree gives the coarse consequence

    H_ext>=2b-K-4bm/L^2.                            (7)

These are finite inequalities, without limiting assumptions.

## 2. Explicit leading-scale bounds when the deficit is nonnegative

Assume for now

    b>=10000,    D=sqrt(8F)-H>=0.                  (8)

Set `x=sqrt(F)/b`, `q=F/b^2=x^2`, and `p=P/b^2`. From (2)-(3),

    (1-2/b)x^2+2-5/b<=sqrt(8)x.                   (9)

First `x<4`: for `x>=4` and `b>=100`, the quadratic term alone is at least `(49/50)*4x>sqrt(8)x`, while `2-5/b>0`, a contradiction. Rearranging (9),

    (x-sqrt(2))^2 <=(2x^2+5)/b <37/b,
    |x-sqrt(2)|<=7/sqrt(b).                        (10)

Since `x+sqrt(2)<6` and `q-1/b<=p<=q`, this proves

    |q-2|<=42/sqrt(b),    |p-2|<=43/sqrt(b),
    3/2<=p<=5/2,    H<=5b.                         (11)

For the last bound, use `H/b<=sqrt(8)x<=4+21/sqrt(b)<=5`. Thus retained mass is positive and every later division by `P` is justified.

The unused part of (4) implies

    E<=H(b+Delta)<=5b^3,
    m=P+E<=6b^3.                                   (12)

Using (3), (7), and (12),

    H_ext>=2b-34,
    H_B/b<=sqrt(8)x-2+34/b.                        (13)

Because `sqrt(8)x-2<=x^2=q<=p+1/b`, division by `p>=3/2` sharpens this to

    H_B/(pb)<=1+35/(pb)<=1+24/b.                   (14)

The cancellation in this step is necessary: separately bounding `q` by `2+O(b^(-1/2))` would lose the stronger cross-volume stability below.

## 3. Quantitative weighted stability

Put

    v=w/b,    a=1-v>=0,    e=E/(Pb),    z=1/b.

Equations (4), (14), and `b+Delta<=b^2-3b` imply

    1/(v+e+z)+e/(1-3/b)<=1+24/b.

In particular,

    f:=1/(v+e+z)+e<=1+24/b.                       (15)

Initially (12) and `p>=3/2` give `e<=10/3<4`. Since `v<=1`,

    f>=1/(1+e+z)+e
      =1+(e^2+ez-z)/(1+e+z).

It follows that

    e^2/(1+e+z)<=25/b.

Initially `1+e+z<6`, so `e^2<=150/b` and `e<13/sqrt(b)`. As `b>=10000`, this implies `1+e+z<6/5`. Substituting that better bound gives

    e^2<=30/b,    e<=6/sqrt(b).                    (16)

To bound the volume deficit, use the exact difference

    1/(v+e+z)-1/(1+e+z)
      =a/[(v+e+z)(1+e+z)]
      >=a/(1+e+z)^2>=25a/36.

The preceding base expression is at least `1-z`. Thus (15) gives

    1-1/b+25a/36<=1+24/b,
    a<=36/b,    b-w<=36.                           (17)

Combining (11) and (16),

    E<=15b^(5/2),    m<=16b^(5/2).                 (18)

The last inequality uses `P<= (5/2)b^2` and `b>=10000`. These are finite stability conclusions for every graph satisfying (8), rather than little-oh statements along a chosen sequence.

## 4. Direct reciprocal and kernel stability

This step avoids selecting a degree threshold and counting exceptional hubs. Set `t=2P` and

    c_u=(1/(2P))sum_{v in N(u) intersect B}ell_v,
    h_u=(1-c_u)/L.

Then `0<=c_u<=min(1,d_u/t)`, `sum c_u=w`, and

    1/d_u<=1/t+h_u.                                (19)

If `d_u>=t`, the first term suffices. Otherwise,

    1/d_u-1/t=(1-d_u/t)/d_u<=(1-c_u)/L.

In reciprocal variables `r=1/x`, `s=1/y`, the kernel from (6) is

    k(r,s)=2r+2s-2rs/(r+s).

Its two partial derivatives lie in `[0,2]`, since, for example, `partial k/partial r=2-2s^2/(r+s)^2`. Hence monotonicity and (19) imply

    K_0(d_u,d_v)<=3/t+2h_u+2h_v.

There are at most `b(b-1)/2` hub edges, and each hub is incident to at most `b-1` of them. Therefore the total first two losses in (6) are at most

    (7b^2-3b)/(2t)+(4b-2)sum h_u
      <=7b^2/(4P)+4b(b-w)/L
      <=7/(4p)+154/b.                              (20)

Here `sum h_u=(b-w)/L`, (17) bounds its numerator by 36, and `(4*36)(50/47)=7200/47<154`.

By (11),

    7/(4p)<=7/8+7|2-p|/(8p)
            <=7/8+26/sqrt(b).                      (21)

The final loss from (6) satisfies, by (3) and (18),

    4m sum 1/d_u^2<=4mb/L^2<=80/sqrt(b).           (22)

Insert (20)-(22) into (6), and use `154/b<= (154/100)/sqrt(b)` for `b>=10000`. This proves the convenient rounded bound

    H_ext>=2b-7/8-110/sqrt(b).                      (23)

Every hub and internal hub edge is covered by this finite charge; no unquantified exceptional set remains.

## 5. Error bound and explicit all-graph threshold

Equations (5), (23), and `P>=F-b` give, under (8),

    H >=(F-b)/(b+1)+2b-7/8-110/sqrt(b)
      =F/(b+1)+2(b+1)-31/8+1/(b+1)-110/sqrt(b)
      >=sqrt(8F)-31/8-110/sqrt(b).                  (24)

Since `q=F/b^2<=5/2`,

    b^(-1/2)=q^(1/4) F^(-1/4)
               <(3/2) F^(-1/4).

Thus (24) implies (1), with 165 in place of its rounded constant 200, whenever (8) holds.

It remains to remove the condition on `b`. Put `M=10000` and suppose `F>=16 M^4`. If `D<0`, (1) already holds. Otherwise, if the terminal count were at most `M`, every original degree in `B` would be at most `M^2`; the retained fractional matching gives

    H>=(F-M)/M^2.

Combining with `D>=0` and writing `y=sqrt(F)>=4M^2` would yield

    y^2-M<=sqrt(8)M^2 y<3M^2 y.

This is impossible because `y(y-3M^2)>=4M^4>M`. Hence `b>M`, so (8) holds. Graphs with fewer than five vertices have `F<=2` and cannot occur here. This proves (1) for every graph above the explicit threshold.

For example, an entirely explicit sufficient threshold for error epsilon is

    F>=max(16*10000^4, (200/epsilon)^4).

No smaller threshold or optimized constant is claimed.

## Validation and finite boundary

Self-review checked all coefficient bounds, the positivity of `P` before normalization, the nonnegative-deficit reduction, the cancellation in (14), the two-stage bound on `e`, the denominator direction in (17), the reciprocal-kernel derivative estimate, all hub-incidence multiplicities, and the bounded-count elimination. The proof supports arbitrary fractional support and nonuniform cross neighborhoods.

This delivers a quantitative refinement without assuming the candidate asymptotic conclusion. Exact-artifact independent review remains required. It does not establish the finite `31/8` bound: (24) retains the explicit negative error `110/sqrt(b)`. That error is a limitation of the proved estimate, not evidence that any graph violates the finite conjecture. No necessity of this error term, obstruction theorem, or novelty assertion is claimed.

The only changed surface is this note. Publication and core integration remain with the parent. Numerical/search usage remains **0 seconds**, literature queries **0**.
