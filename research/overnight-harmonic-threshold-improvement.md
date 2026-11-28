# An analytic improvement of the eventual finite harmonic threshold

Written 2026-11-28. This symbolic note proves the following candidate threshold improvement, pending independent exact-artifact audit:

> Every finite simple graph with maximum fractional matching mass
>
>     F>=9*100^4=900,000,000
>
> satisfies the strict inequality
>
>     H>sqrt(8F)-31/8.                              (1)

This replaces the earlier sufficient threshold `16*10000^4=1.6*10^17`. It does not prove the universal finite conjecture below the new threshold or claim an optimized threshold. No numerical search or parameter experiment is used.

## Scope, plan, and accepted inputs

Only this note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, solver, enumeration, scripts, core changes, publication, commits, queries, or new delegates were used. Parent audit and integration remain separate. The project adapter is absent; no replacement instructions are created.

The plan is to replace the earlier tight stability region by a wider region sufficient for the same finite derivative certificate, preserve the positive `1/(b+1)` term in its final scalar bound, and then exclude small greedy counts explicitly. The result follows from finite inequalities throughout, without assuming the universal finite conjecture or taking an asymptotic limit.

Direct accepted inputs:

- `overnight-harmonic-finite-frontier.md`, SHA-256 `8183cf5456e5bbbdb4dd4a14c0174b9b582143a2fcb3255f1cdd849d61ff1b46`, for its finite original-degree certificate `Q` and its paid reciprocal/kernel construction.
- `overnight-harmonic-degree-dichotomy.md`, SHA-256 `971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`, for the exact greedy certificate valid at `b>=100`.

The necessary statements are restated below. No result with an unproved smaller threshold is assumed.

## 1. Exact setup and finite certificates

For a graph on at least five vertices, select maximum-current-degree vertices into `A` until

    b=|A|>=5,    Delta(G[B])<=b^2-4b,    B=V\A.

For terminal `b>=6`, every selected original degree is at least

    L=b^2-6b+6.

From an optimal fractional matching, retain only weights inside `B`. Let their mass be `P`, their loads `ell_v`, and put

    m=e(B),    E=m-P>=0,    F-b<=P<=F.

When `P>0`, write

    w=(1/(2P))sum_{v in B}ell_v d_A(v),
    a=b-w in [0,b].

All degrees are original unless explicitly labeled internal. The weighted used/unused split gives

    H_B>=P/[1+w+E/P]+E/(b+Delta).                  (2)

For every terminal `b>=100`, the accepted greedy certificate is

    H>=alpha F+2b-K-b alpha,
    alpha=1/(b+1)-4b/L^2,
    K=(7b^2-3b)/(2L).                              (3)

Useful consequences at `b>=100` are

    L>=(47/50)b^2,
    4b/L^2<=5/b^3,
    1-2/b<=b alpha<=1,
    K<4.                                          (4)

The corresponding coarse external charge is

    H_ext>=2b-K-4bm/L^2.                            (5)

The more precise finite certificate from the accepted frontier note is

    H>=Q(a,E),                                    (6)

    Q(a,E)=P/[b+1-a+E/P]+E/(b^2-3b)+2b
       -7b^2/(4P)-4ba/L
       -b(P+E)/P^2
       -4(P+E)a/L^2-2(P+E)a/(LP).

It holds whenever `b>=100` and `P>0`; the old cutoff `b>=10000` was used only to prove monotonicity in a tighter parameter region, not to derive (6). In particular, its denominator is positive for every `a in [0,b]` and `E>=0`. The certificate follows from (2) and the individual-degree inequalities

    1/d_u<=1/(2P)+(1-c_u)/L,
    1/d_u^2<=1/(4P^2)+(1-c_u)(1/L+1/(2P))/L,

where `c_u=(1/(2P))sum_{v in N(u) intersect B}ell_v`, `0<=c_u<=min(1,d_u/(2P))`, and `sum c_u=w`. The internal-hub kernel in reciprocal variables has both partial derivatives in `[0,2]`. These statements, the unused-edge coefficient, and `b+Delta<=b^2-3b` have no additional large-`b` hypothesis.

## 2. A wider stability region suffices already at b>=100

Assume

    D=sqrt(8F)-H>=0,    b>=100.

Put `x=sqrt(F)/b` and `p=P/b^2`. Equations (3)-(4) give

    g_b(x):=(1-2/b)x^2-sqrt(8)x+2-5/b<=0.          (7)

We first establish exact coarse bounds

    11/10<x<2,
    6/5<p<4,
    H<6b.                                         (8)

For `x>=2`, the derivative of `g_b` is positive, and using `sqrt(8)<17/6` gives

    g_b(2)>(49/50)*4-17/3+39/20=61/300>0.

Thus `x<2`. On `0<=x<=11/10`, the derivative of `g_b` is negative, so its minimum there is at `11/10`, where

    g_b(11/10)
      >(49/50)*(121/100)-187/60+39/20
       =287/15000>0.

Therefore `x>11/10`. Since `x^2-1/b<=p<=x^2`, this proves `p>121/100-1/100=6/5` and `p<4`. Also `H/b<=sqrt(8)x<6`, completing (8). In particular the retained mass is positive before it is used in a denominator.

The unused part of (2) gives `E<6b^3`. Consequently

    m=P+E<4b^2+6b^3<=(151/25)b^3.

Equations (4)-(5) imply

    H_ext>2b-35.

Using `sqrt(8)x-2<=x^2<=p+1/b`, we obtain

    H_B/(pb)<=1+36/(pb)<1+30/b.                    (9)

Set `v=w/b`, `e=E/(Pb)`, and `z=1/b`. From (2),

    f:=1/(v+e+z)+e<=H_B/(pb)<1+30/b.              (10)

Here replacing `e/(1-3/b)` by `e` only weakens the full normalized split. Since `v<=1`,

    f>=1/(1+e+z)+e.

The right side is increasing in `e>=0`. If `e>=1`, it is at least `1+1/(2+1/b)`, which exceeds `1+30/b` whenever `b^2>60b+30`, in particular for `b>=100`. This contradicts (10). Hence

    e<1,    E/P<b,
    m=P+E<4b^2(1+b)<=(101/25)b^3.                (11)

No bound smaller than `a<=b` is needed. In particular neither the old estimate `a<=36` nor `E/P<=6sqrt(b)` is used in the improved proof.

## 3. Monotonicity of the same finite certificate

Fix the actual `P,E`, and vary `a` from zero to its actual value in `[0,b]`. The denominator in (6) stays positive and, by (11), is smaller than

    b+1+E/P<2b+1<=(201/100)b.

Therefore the positive derivative term satisfies

    P/[b+1-a+E/P]^2
       >(6/5)/(201/100)^2
       =12000/40401>2/7.

Meanwhile (4), (8), and (11) give

    4b/L<5/b,
    4m/L^2<(40400/2209)/b<19/b,
    2m/(LP)=2(1+E/P)/L<(101/47)/b<3/b.

Thus

    partial Q/partial a>2/7-27/b>=2/7-27/100>0.    (12)

It follows that `Q(a,E)>=Q(0,E)`. At `a=0`, for every intermediate nonnegative `E`,

    partial Q(0,E)/partial E
      >=1/(b^2-3b)-1/(b+1)^2-b/P^2
      >=[3-25/36]/b^3>0.                          (13)

The second line uses `1/(b^2-3b)>=1/b^2+3/b^3`, `1/(b+1)^2<=1/b^2`, and `P>(6/5)b^2`. Consequently

    H>=Q(a,E)>=Q(0,0)
      =P/(b+1)+2b-b(7b+4)/(4P).                   (14)

This proves the same defect cancellation on a much wider finite region, rather than assuming the earlier tight stability estimates remain valid at a smaller cutoff.

## 4. A scalar alternative covering the wider mass interval

Now suppose simply `b>=100` and `b^2<=P<=4b^2`; these conditions include (8). Define the gap

    R=P/(b+1)+2b-b(7b+4)/(4P)
                  +31/8-sqrt(8(P+b)).

Put `P_0=2b^2+3b+2`, `delta=P_0-P`. The exact AMGM decomposition is

    R=G+7/8+1/(b+1)-b(7b+4)/(4P),
    G=[sqrt(P+b)-sqrt(2)(b+1)]^2/(b+1).

If the last rational loss is at most `7/8`, then `R>=1/(b+1)>0`. Otherwise,

    b(7b+4)/(4P)-7/8
       =(7delta-13b-14)/(8P)>0.                   (15)

Its numerator is positive and `delta>0`. The AMGM gap obeys

    G=delta^2/[(b+1)(sqrt(P+b)+sqrt(2)(b+1))^2]
      >delta^2/(13b^3).                            (16)

To check the denominator bound, `P<=4b^2` gives `sqrt(P+b)<(41/20)b`. Also `sqrt(2)<10/7` and `b+1<=(101/100)b` imply `sqrt(2)(b+1)<(29/20)b`. Thus their sum is less than `(7/2)b`, and the full denominator is less than `(4949/400)b^3<13b^3`.

Since the numerator in (15) is positive and `P>=b^2`, its fraction is at most `(7delta-13b-14)/(8b^2)`. Also `1/(b+1)>=9/(10b)`. Putting `k=delta/b`, equations (15)-(16) therefore yield

    R>[k^2/13-7k/8+101/40]/b+14/(8b^2).

The bracket is strictly positive for every real `k`:

    k^2/13-7k/8+101/40
       =(1/13)(k-91/16)^2+47/1280>0.              (17)

This proves `R>0` throughout the wider interval. The positive term `1/(b+1)`, retained in this scalar alternative, is what allows a wider `P` range than the earlier proof. Combining (14)-(17),

    H>sqrt(8(P+b))-31/8>=sqrt(8F)-31/8             (18)

for every graph with nonnegative deficit and terminal `b>=100`.

## 5. Eliminating small greedy counts

Put `M=100` and assume `F>=9M^4`. Graphs with negative deficit already satisfy (1). Otherwise, if the terminal count were at most `M`, every remaining original degree would be at most `M^2`, and the retained matching would give

    H>=(F-M)/M^2.

With `y=sqrt(F)>=3M^2`, nonnegative deficit would imply

    y^2-M<=sqrt(8)M^2 y<(17/6)M^2 y.

This is impossible because

    y[y-(17/6)M^2]>=(1/2)M^4>M.

Thus the terminal count is greater than `M`; (18) applies. Graphs with fewer than five vertices have bounded `F<=2` and are irrelevant above the threshold. This proves (1), including strictness, with the displayed universal quantifiers.

## Validation and exact remaining bottleneck

Self-review checked the monotonicity signs for `g_b`, the two rational endpoint margins, positivity of `P`, normalization of the full used/unused split, the implication `e<1`, the entire scalar variation interval `a in [0,b]`, all derivative constants, the positive-numerator condition before weakening (15), the denominator bound in (16), the completed square (17), the direction `F<=P+b`, and the bounded-count exclusion.

The old `b>=10000` threshold came from unnecessarily demanding small cross-volume deficit and square-root-scale excess. The finite cancellation only needs `e<1`, and it tolerates every `a in [0,b]` once (12) holds. The remaining cutoff `b>=100` is where the accepted greedy coefficient bounds and the displayed coarse rational inequalities are simultaneously justified here. No optimality of that cutoff is claimed, and this proof says nothing conclusive about possible counterexamples below `F=900,000,000`.

Independent exact-artifact audit is required before promotion. The universal finite `31/8` conjecture remains unresolved below the new threshold. No shared core or public artifact is changed; numerical/search usage remains **0 seconds**, literature queries **0**.
