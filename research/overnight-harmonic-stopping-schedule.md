# A changed stopping schedule lowers the eventual finite harmonic threshold

Written 2026-11-28. Candidate finite theorem, pending independent exact-artifact review:

> Every finite simple graph with maximum fractional matching mass
>
>     F>=7,777,636
>
> satisfies `H>sqrt(8F)-31/8`.

This uses a different greedy rule, `Delta<=b^2-6b`, rather than the earlier `b^2-4b`. Its finite defect cancellation holds at every terminal `b>=35`. It does not prove the universal finite inequality below the new threshold, or optimize the stopping schedule. No numerical experiment or enumeration was used.

## Scope, plan, and fixed inputs

Only this note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, scripts, core edits, commits, publication, contacts, or delegates were used. Parent audit and promotion remain separate.

The preceding fixed sources are `overnight-harmonic-small-hub-frontier.md`, SHA-256 `4b73bc8f5e4b87dbd0935466604b77ca16c7a6e45dab7002bf083d6acdc40ae0`, and `overnight-harmonic-threshold-improvement.md`, SHA-256 `5430662878ee53219fbc006a3a8a2537fc5c5e6b1a41c62bedf1abf19c912a36`. Their individual-degree charge and finite reciprocal estimates are used algebraically. No claim that the old greedy degree floor survives the changed rule is made.

The plan is to derive the new floor and surplus coefficient, exploit the sharper hypothesis of a putative violation, keep the surplus dependence in its scalar bound, and then prove finite derivative and bounded-count estimates. This is distinct from rechecking the old excess polynomial or a nonregular-core transformation.

## 1. The analytic schedule tradeoff

For an integer gamma, the stopping rule `Delta<=b^2-gamma*b` gives, at a terminal count beyond the forced initial phase, the selected original degree floor

    L_gamma=b^2-(gamma+2)b+(gamma+2).

The last selection had integer current degree greater than `(b-1)^2-gamma*(b-1)`, and earlier current maxima were no smaller. The core harmonic floor uses `b+Delta<=b^2-(gamma-1)b`, so its excess coefficient is

    delta_gamma=1/[b^2-(gamma-1)b]
                       -1/(b+1)^2-4b/L_gamma^2.

At large `b` its leading coefficient is `(gamma-3)/b^3`. Thus increasing gamma improves surplus absorption while worsening the original-degree floor by an additional linear term. This is a tradeoff, not monotonic improvement of all bounds.

Here choose **gamma=6**, and force the first seven selections. For a graph of order at least seven, select maximum-current-degree vertices until

    b>=7,    Delta(G[B])<=b^2-6b.                 (1)

The process terminates by selecting every vertex if necessary. For every terminal `b>=8`, all selected original degrees are at least

    L=b^2-8b+8.                                   (2)

For terminal `b>=35`,

    L>=(7/9)b^2.                                  (3)

Indeed `9L-7b^2=2b^2-72b+72` is positive at `b=35` (value 2) and increasing thereafter.

## 2. A positive excess coefficient already at b>=35

As before retain an optimal fractional matching only inside `B`, with mass `P`, internal edge count `m`, and real surplus `E=m-P>=0`. Then `F-b<=P<=F`. Weighted used/unused coefficients and the individual external charge give

    H>=alpha P+2b-K+delta E,
    alpha=1/(b+1)-4b/L^2,
    K=(7b^2-3b)/(2L),
    delta=1/(b^2-5b)-1/(b+1)^2-4b/L^2.           (4)

These estimates require only the changed floor (2) and the changed unused denominator `b^2-5b`; the external charge itself is unchanged.

For `b>=35`, (3) gives

    4b/L^2<=324/(49b^3)<7/b^3,
    1/(b^2-5b)-1/(b+1)^2
      =(7b+1)/[b(b-5)(b+1)^2]
      >=[7*(35/36)^2]/b^3>324/(49b^3).            (5)

The final rational comparison is `8575*49>324*1296`, namely `420175>419904`. Hence `delta>0`. Also

    1-2/b<=b alpha<=1,    alpha>0,    K<9/2.       (6)

For the lower alpha bound use `b/(b+1)-7/b^2>=1-2/b`; its cleared numerator is `b^2-5b-7>0`. The bound on `K` follows from (3), with the negative numerator term `-3b` giving strictness. Thus

    H>=alpha F+2b-K-b alpha.                       (7)

## 3. Use the actual violation hypothesis to locate P

To prove the strict target inequality it suffices to exclude graphs satisfying

    sqrt(8F)-H>=C_0,    C_0=31/8.                 (8)

This is stronger than merely nonnegative deficit. That extra constant is retained in the finite estimates rather than discarded.

For `x=sqrt(F)/b`, equations (6)-(8) imply

    g_b(x)=(1-2/b)x^2-sqrt(8)x+2-13/(8b)<=0,      (9)

since `K+b alpha-C_0<9/2+1-31/8=13/8`.

For `x>=2` the derivative of `g_b` is positive, and

    g_b(2)>1/3-77/(8b)>0

for `b>=35`, using `sqrt(8)<17/6`. Thus `x<2`. For the lower bound put `x_0=sqrt(1+1/b)`. The function decreases on `[0,x_0]`, and the reciprocal-free tangent estimate `sqrt(1+t)<=1+t/2` yields

    g_b(x_0)>1/6-97/(24b)-2/b^2>0.                (10)

The final cleared numerator is `4b^2-97b-48`, positive at 35 and increasing thereafter. Thus `x>x_0`. With `p=P/b^2` and `x^2-1/b<=p<=x^2`,

    1<p<4.                                        (11)

In particular `P>0` before any normalized retained-weight expression is used.

## 4. Stronger unused weight forces E/(Pb)<1/3

Define retained loads `ell_v`, weighted cross volume `w=(2P)^(-1)sum ell_v d_A(v)`, and

    v=w/b in [0,1],    e=E/(Pb)>=0,    z=1/b.

The normalized core certificate for the changed rule is

    H_B/(pb)>=1/(v+e+z)+e/(1-5/b)
                       >=1/(1+e+z)+e/(1-5/b).    (12)

The coarse external bound is `H_ext>=2b-K-4bm/L^2`. Keeping (8), and using `sqrt(8)x-2<=x^2<=p+1/b`, gives

    H_B/(pb)<=1+A+gamma e,
    A=(K+1-C_0)/(pb)+4b^2/L^2,
    gamma=4b^3/L^2.                               (13)

The possible sign of `K+1-C_0` causes no problem: since it is less than `13/8`, `p>1` implies the uniform upper bound

    A<=13/(8b)+324/(49b^2),
    gamma<=324/(49b)<1/5.                         (14)

If that numerator is negative, its quotient is negative and still below the displayed positive bound.

Put `phi(e)=1/(1+e+z)+e/(1-5/b)-gamma e`. Equations (12)-(13) give `phi(e)<=1+A`. On `e>=1/3`,

    phi'(e)>1-1/5-9/16>0.

At `e=1/3`, use the tangent bounds

    1/(4/3+1/b)>=3/4-9/(16b),
    1/[3(1-5/b)]>=1/3+5/(3b).

Together with (14), these imply

    phi(1/3)-(1+A)
      >=1/12-[25/48+108/49]/b-324/(49b^2)
       =[196b^2-6409b-15552]/(2352b^2)>0.         (15)

The numerator is positive at `b=35` (value 233) and increasing thereafter. Since `phi` increases beyond this point, (15) excludes every `e>=1/3`. Therefore

    E/P<b/3,
    m=P(1+E/P)<4b^2(1+b/3).                      (16)

The surplus estimate is explicit and finite. No asymptotic stability assumption is substituted for it.

## 5. The paid defect certificate is monotone at b>=35

Let `a=b-w`. The individual reciprocal and reciprocal-square charge gives the same finite expression as before, with the changed `L` and unused denominator:

    H>=Q(a,E),

    Q(a,E)=P/[b+1-a+E/P]+E/(b^2-5b)+2b
       -7b^2/(4P)-4ba/L-b(P+E)/P^2
       -4(P+E)a/L^2-2(P+E)a/(LP).                 (17)

This follows from the exact used/unused split and the external kernel charge. Its use requires only (1)-(2), `L>0` and `P>0`, all already established; it does not assume a prior monotonicity cutoff.

Hold actual `P,E` fixed and vary `a` through `[0,b]`. The denominator is positive, and (16) bounds it above by `(4/3+1/35)b=(143/105)b`. Consequently the positive term in `partial_a Q` exceeds `(105/143)^2>1/2`.

The three losses obey

    4b/L<=36/(7b)<6/b,
    4m/L^2<(49248/5145)/b<10/b,
    2m/(LP)=2(1+E/P)/L<(228/245)/b<1/b.           (18)

For the middle bound use `m<4b^3(1/3+1/35)=(152/105)b^3`; for the last use `L>=(7/9)b^2`. Thus

    partial_a Q>1/2-17/b>=1/2-17/35>0.

After putting `a=0`, for every intermediate `E>=0`,

    partial_E Q(0,E)
      >=1/(b^2-5b)-1/(b+1)^2-b/P^2
      >[5-1]/b^3>0.                              (19)

Therefore

    H>=Q(a,E)>=Q(0,0)
      =P/(b+1)+2b-b(7b+4)/(4P).                   (20)

No graph realization of intermediate scalar values is used. The changed stopping rule improves the excess floor but does not change the final scalar expression.

## 6. Scalar positivity remains valid at b>=35

For `b>=35`, `b^2<=P<=4b^2`, define the gap

    R=P/(b+1)+2b-b(7b+4)/(4P)+31/8-sqrt(8(P+b)).

Put `P_0=2b^2+3b+2`, `delta=P_0-P`. The exact AM-GM decomposition is

    R=G+7/8+1/(b+1)-b(7b+4)/(4P),
    G=[sqrt(P+b)-sqrt(2)(b+1)]^2/(b+1).

If the last rational term is at most `7/8`, the gap is positive. Otherwise its excess is `(7delta-13b-14)/(8P)>0`. Rationalization of `G` has denominator

    (b+1)[sqrt(P+b)+sqrt(2)(b+1)]^2.

The square roots are bounded by `(41/20)b` and `(3/2)b`, respectively. For the latter, `sqrt(2)<17/12` and `(b+1)/b<=36/35` give `sqrt(2)(b+1)<(51/35)b<(3/2)b`. Hence the denominator is less than

    (36/35)(71/20)^2 b^3=(181476/14000)b^3<13b^3.

Thus `G>delta^2/(13b^3)`. Using the positive excess numerator, `P>=b^2`, and `1/(b+1)>=9/(10b)`, the same exact completion as in the accepted scalar source gives, with `k=delta/b`,

    R>[k^2/13-7k/8+101/40]/b+14/(8b^2)>0,
    k^2/13-7k/8+101/40
          =(k-91/16)^2/13+47/1280.

Equations (20) and `F<=P+b` therefore give `H>sqrt(8F)-31/8`, contradicting (8). This excludes all putative violations with terminal `b>=35`, including equality in the target inequality.

## 7. Bounded counts and the explicit threshold

If terminal `b<=34`, the changed stop rule bounds every remaining original degree by

    b+Delta<=b^2-5b<=34^2-5*34=986.

The retained matching gives `H>=(F-34)/986`. Put `d_0=986`. For

    F>=8d_0^2+68=7,777,636,

the quantity `F-34` is positive and

    (F-34)^2-8d_0^2F
        =F[F-(8d_0^2+68)]+34^2>0.

Thus `H>sqrt(8F)`, which rules out (8). Graphs of order below seven have `F<=3` and cannot occur above the threshold. Combining both terminal-count branches proves the stated eventual finite theorem.

## Remaining boundary and validation

The new schedule trades a worse minimum selected degree for a stronger unused-edge floor. Its quantitative surplus gain, together with retaining the full violation constant `31/8`, makes defect cancellation possible at 35 hubs. Neither a globally optimal gamma nor a smallest valid terminal cutoff is claimed. Reducing the remaining bounded mass interval to compressed graphs does not verify the finite conjecture on that interval.

Self-review checked the new forced initial phase, last-selection integer floor, all schedule-dependent denominators, the strict surplus comparison (5), positivity of alpha, use of the exact violation hypothesis, the root tests, all rational margins in (15), both full defect-variation paths, the scalar denominator at 35, the exact degree cap986, and strictness after squaring positive quantities. The proof uses fractional loads without assuming integrality.

The candidate theorem requires independent exact-artifact audit before promotion. Universal finite `31/8`, a best threshold, and historical novelty remain unresolved. Numerical/search diagnostic usage **0 seconds**, literature queries **0**. Only this research note is delivered.
