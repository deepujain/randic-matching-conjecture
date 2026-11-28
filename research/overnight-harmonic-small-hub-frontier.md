# An exact small-hub frontier and a lower eventual harmonic threshold

Written 2026-11-28. Candidate finite improvement, pending independent exact-artifact review:

> Every finite simple graph with maximum fractional matching mass
>
>     F>=44,180,100
>
> satisfies `H>sqrt(8F)-31/8`.

The same greedy stopping rule now suffices whenever its terminal hub count is at least **51**, replacing the accepted sufficient cutoff 100. The remaining bounded-count case is excluded using its exact degree cap and a squared comparison. No numerical enumeration or parameter experiment was used.

This still leaves the universal finite inequality below the threshold unresolved. A precise obstruction to extending the present excess-absorption step through `b=50` is identified at the end; it is not a graph counterexample.

## Scope, plan, and directly read sources

Only this report is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, script, core edit, commit, publication, contacts, or delegates were used. Parent audit and promotion remain separate.

I read the accepted `overnight-harmonic-threshold-improvement.md`, SHA-256 `5430662878ee53219fbc006a3a8a2537fc5c5e6b1a41c62bedf1abf19c912a36`, and the compression note `overnight-harmonic-bounded-mass.md`, SHA-256 `71582bf893b1d6c5909f8ecb0c8855531bd6fb8954b825af0241bc7b5281d944`. Both source hashes were checked directly. The latter does not supply a stronger lower envelope by itself; its enormous finite graph bound is not treated as an executed verification.

The plan is to check the exact excess polynomial rather than inherit a convenient cutoff, retain the dependence on excess in the coarse external charge, prove the same finite defect cancellation on that region, and sharpen the bounded-count exclusion. This does not repeat the previously established nonregular-core envelope obstruction.

## 1. The same greedy certificate is valid at b>=51

Select maximum-current-degree vertices into `A` until

    b=|A|>=5,    Delta(G[B])<=b^2-4b.

For terminal `b>=6`, every selected original degree is at least

    L=b^2-6b+6.

Retain an optimal fractional matching only inside `B`, of mass `P`, and put `m=e(B)`, `E=m-P>=0`. Thus `F-b<=P<=F`. The exact used/unused and external estimates from the accepted sources give

    H>=alpha P+2b-K+delta_b E,
    alpha=1/(b+1)-4b/L^2,
    K=(7b^2-3b)/(2L),
    delta_b=1/(b^2-3b)-1/(b+1)^2-4b/L^2.          (1)

The denominator of `delta_b` is positive for `b>=6`. Its numerator after multiplication by `b(b-3)(b+1)^2 L^2` is exactly

    N_b=(5b+1)L^2-4b^2(b-3)(b+1)^2
       =b^5-55b^4+248b^3-300b^2+108b+36
       =b^3[b(b-55)+248]-300b^2+108b+36.

For `b>=51`, the expression `b(b-55)+248` increases and is at least 44. Hence `N_b>=44b^3-300b^2+108b+36>0`. Therefore `delta_b>0` throughout this range.

The following coarser bounds hold already there:

    L>=(7/8)b^2,
    4b/L^2<=256/(49b^3)<6/b^3,
    1-2/b<=b alpha<=1,
    K<4.                                          (2)

For the first, `8L-7b^2=b^2-48b+48>0` for `b>=51`. The bound on `b alpha` follows from `b/(b+1)-6/b^2>=1-2/b`; its cleared numerator is `b^2-4b-6>0`. The final comparison is equivalent to `b^2-45b+48>0`. In particular `alpha>0`, and (1) gives the finite greedy certificate

    H>=alpha F+2b-K-b alpha.                       (3)

## 2. The retained matching has b^2<P<4b^2

Assume nonnegative deficit `sqrt(8F)-H>=0`, and terminal `b>=51`. Set `x=sqrt(F)/b` and `p=P/b^2`. Equations (2)-(3) imply

    g_b(x)=(1-2/b)x^2-sqrt(8)x+2-5/b<=0.          (4)

First `x<2`. On `x>=2` the derivative is positive, and, using `sqrt(8)<17/6`,

    g_b(2)>1/3-13/b>=4/51>0.

For the lower bound put `x_0=sqrt(1+1/b)`. The function `g_b` is decreasing on `[0,x_0]`, since `x_0<sqrt(2)`. The tangent bound `sqrt(1+t)<=1+t/2` gives

    g_b(x_0)>1/6-89/(12b)-2/b^2>0.                (5)

The final numerator after multiplication by `12b^2` is `2b^2-89b-24`, which is at least `51*13-24>0` for `b>=51`. Thus `x>x_0`. Since `x^2-1/b<=p<=x^2`,

    1<p<4,    P>0,    H<6b.                       (6)

Positivity of retained mass is established before defining weighted cross-volume quantities below.

## 3. Retaining the excess dependence forces e<1/2

Let

    w=(1/(2P))sum_{v in B}ell_v d_A(v),
    v=w/b in [0,1],    e=E/(Pb)>=0,    z=1/b.

The exact normalized used/unused certificate implies

    H_B/(pb)>=1/(v+e+z)+e/(1-3/b)
                       >=1/(1+e+z)+e.             (7)

Use the coarse external bound without first replacing `m` by a constant multiple of `b^3`:

    H_ext>=2b-K-4bm/L^2.

The identity `sqrt(8)x-2<=x^2<=p+1/b` and nonnegative deficit give

    H_B/(pb)<=1+(K+1)/(pb)+4m/(pL^2)
              =1+A+gamma e,
    A=(K+1)/(pb)+4b^2/L^2,
    gamma=4b^3/L^2.                               (8)

By (2), (6), and `b>=51`,

    (K+1)/(pb)<1/10,
    4b^2/L^2<=256/(49b^2)<1/400,
    gamma<=256/(49b)<2/19,
    gamma/2<1/19,
    z<1/50.                                       (9)

All comparisons are rational. For example the two tight endpoint checks are `256*400<49*51^2` and `256*19<2*49*51`.

Define `phi(e)=1/(1+e+z)+(1-gamma)e`. Equations (7)-(8) imply `phi(e)<=1+A`. On `e>=1/2`,

    phi'(e)>1-2/19-4/9>0.

At `e=1/2`, the bound on `z` gives `1/(3/2+z)+1/2>22/19`, so

    phi(1/2)>21/19,
    1+A<441/400<21/19.                            (10)

This contradiction excludes every `e>=1/2`. Hence

    E/P<b/2,
    m=P(1+E/P)<4b^2(1+b/2)<(21/10)b^3.           (11)

The gain over the preceding proof is this self-contained `e<1/2` estimate. It uses no tight asymptotic stability region or assumption that all matching loads equal one.

## 4. Defect cancellation holds on this wider small-b region

Write `a=b-w` for the cross-volume deficit. The finite original-degree certificate is

    H>=Q(a,E),

    Q(a,E)=P/[b+1-a+E/P]+E/(b^2-3b)+2b
       -7b^2/(4P)-4ba/L-b(P+E)/P^2
       -4(P+E)a/L^2-2(P+E)a/(LP).                 (12)

Its derivation in the accepted frontier source requires only `b>=6`, `L>0`, `P>0` and the displayed greedy internal-degree bound: used/unused weights, the individual reciprocal and reciprocal-square estimates at `2P`, and the kernel partial-derivative bounds. The larger cutoffs in the earlier reports were used to obtain a monotonicity region, not in deriving this formula. Thus (12) is available at `b>=51`.

Hold actual `P,E` fixed and vary `a` through `[0,b]`. The denominator remains positive, and (11) gives

    b+1-a+E/P<=b+1+E/P<(38/25)b.

Therefore the positive term in `partial_a Q` is greater than `625/1444>3/7`. Its three loss terms satisfy

    4b/L<5/b,
    4m/L^2<(2688/245)/b<11/b,
    2m/(LP)=2(1+E/P)/L<(b+2)/L<2/b.

The middle bound uses (11) and `L>=(7/8)b^2`. Consequently

    partial_a Q>3/7-18/b>=3/7-18/51>0.            (13)

Thus `Q(a,E)>=Q(0,E)`. At `a=0`, for every intermediate `E>=0`,

    partial_E Q(0,E)
      >=1/(b^2-3b)-1/(b+1)^2-b/P^2
      >[3-1]/b^3>0,                              (14)

using `P>b^2`. It follows that

    H>=Q(a,E)>=Q(0,0)
      =P/(b+1)+2b-b(7b+4)/(4P).                   (15)

Both derivative signs hold throughout the required paths. No realization of an intermediate tuple as a graph is assumed.

## 5. The scalar gap remains positive at b>=51

The accepted scalar proof only needs its elementary denominator estimates updated. For `b>=51` and `b^2<=P<=4b^2`, put

    R=P/(b+1)+2b-b(7b+4)/(4P)+31/8-sqrt(8(P+b)),
    P_0=2b^2+3b+2,    delta=P_0-P.

The exact decomposition is

    R=G+7/8+1/(b+1)-b(7b+4)/(4P),
    G=[sqrt(P+b)-sqrt(2)(b+1)]^2/(b+1).

If the last rational loss is at most `7/8`, then `R>0` directly. Otherwise its excess is `(7delta-13b-14)/(8P)>0`. Rationalizing the square in `G`, its denominator is

    (b+1)[sqrt(P+b)+sqrt(2)(b+1)]^2.

Here `sqrt(P+b)<(41/20)b`. Also

    sqrt(2)(b+1)<(17/12)(52/51)b
                    =(221/153)b<(29/20)b.

Thus the sum of square roots is less than `(7/2)b`, and the full denominator is less than

    (52/51)(49/4)b^3=(637/51)b^3<13b^3.

It follows that `G>delta^2/(13b^3)`. Since the excess numerator is positive, replacing `P` by its lower bound `b^2` gives an upper bound on the loss being subtracted. With `k=delta/b` and `1/(b+1)>=9/(10b)`,

    R>[k^2/13-7k/8+101/40]/b+14/(8b^2)>0,

because

    k^2/13-7k/8+101/40
       =(k-91/16)^2/13+47/1280>0.

Combining with (15) and `F<=P+b` proves

    H>sqrt(8F)-31/8                               (16)

for nonnegative-deficit graphs with terminal `b>=51`. Negative-deficit graphs already satisfy it.

## 6. Exact bounded-count exclusion lowers the mass threshold

It remains to exclude terminal counts `b<=50` at large `F`. For every remaining vertex in `B`, its original degree is at most

    b+Delta<=b^2-3b<=50^2-3*50=2350.

The retained matching has mass at least `F-50`, so

    H>=(F-50)/2350.                               (17)

Put `d_0=2350`, and assume

    F>=8d_0^2+100=44,180,100.

Then `F-50>0`, and the exact identity

    (F-50)^2-8d_0^2 F
       =F[F-(8d_0^2+100)]+2500>0

implies `(F-50)/d_0>sqrt(8F)`, contradicting nonnegative deficit. Thus every graph above this mass threshold either already has negative deficit or has terminal `b>=51`, where (16) applies. Graphs of order less than five have `F<=2` and cannot appear in this range.

This proves the claimed eventual finite theorem with strict inequality. The bounded-count exclusion uses the exact quadratic degree cap rather than `50^2`, and a squared comparison rather than a coarse constant multiple of its square.

## 7. Exact obstruction to the present absorption step at b=50

The new cutoff is not asserted to be optimal for the graph theorem. It is, however, a real boundary of the particular nonnegative-excess absorption used in (1). At `b=50`, the displayed exact numerator becomes

    N_50=-2*50^3-300*50^2+108*50+36<0.

Hence `delta_50<0`. One cannot drop the excess term as nonnegative there and invoke certificate (3) unchanged. Proving the all-mass theorem by further reducing the cutoff needs a different stopping rule, a paid use of the negative excess term, another lower bound for the smaller branch, or more structural information from compression. This is an obstruction to a stated algebraic step; it is not a graph realizing that negative slack or a counterexample to the finite `31/8` conjecture.

The earlier compression theorem supplies a finite remaining search space but no sharper lower envelope on it. No enumeration is proposed or executed here. The outstanding finite mass interval has been reduced analytically, not resolved by finiteness.

## Validation and handoff

Self-review checked the exact excess numerator and its sign range; all lower bounds on `alpha,L,P`; the lower root test at `sqrt(1+1/b)`; the excess-dependent normalization in (8); every rational inequality in the `e<1/2` argument; positivity throughout both defect paths; the scalar denominator and completed square; the direction `F<=P+b`; the exact degree cap2350; and strictness after squaring positive quantities in the bounded branch.

Independent exact-artifact review is required before promoting the new threshold. No universal finite solution, optimal hub cutoff, enumeration, or novelty claim is made. Numerical/search diagnostic usage **0 seconds**, literature queries **0**. Only this note is delivered.
