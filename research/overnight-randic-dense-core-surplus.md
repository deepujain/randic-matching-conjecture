# Unused core credit pays degree inflation in a growing-average Randić class

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite surplus refinement and family theorem, pending independent exact-artifact review.** Retaining unused original core-edge weight can remove the average-degree dependence from the one-third correction under an explicit finite payment condition. The condition allows core average degree to grow without bound. An exact family also shows that no unconditional virtual degree-one replacement follows for arbitrary nonregular cores.

## Scope and main conclusion

Let a finite simple core `C` on `n` vertices have a fractional perfect matching. Completely join it to an arbitrary simple graph on `b` hubs, with `1<=b<=n`. There are no other vertices. Write

    q=2e(C)/n>=1,       K=max internal core degree,
    p_j=internal degree of hub j,
    P_H=sum_(j=1)^b 1/sqrt(n+p_j),
    N=n+b,             F=F(G),
    E=e(C)-n/2=n(q-1)/2>=0.

All graph degrees and contributions below are original degrees in this fixed join. Define

    Lambda(q)=1/(b+K)-1/[(b+1)(b+q)]
       -2P_H/[sqrt(b+1)sqrt(b+q)(sqrt(b+1)+sqrt(b+q))].  (1)

If `Lambda(q)>=0`, then

    R(G)>=K_*F^(2/3)-(2F)^(1/3)-(1+54sqrt(2)),
    K_*=3/2^(1/3).                                     (2)

One concrete growing-average regime in which (1) is nonnegative is

    b>=4,       n>=b^3,       K<=b^2/4.                 (3)

No cap on q independent of b is required in (3); nonregular cores with q growing as a positive multiple of `b^2` are allowed. A second, alternative sufficient regime is

    n>=b^3,
    b+q>=3(b+K)/b.                                     (4)

The exact criterion (1) is stronger than these convenient specializations. None is claimed necessary or a universal reduction. The correction order one-third and its coefficient one on `(2F)^(1/3)` in this conditional family class cannot be improved: the already recorded matching-core sharp sequence belongs to (3) for large parameters.

## Source receipts and actual work

Directly reread starting source `overnight-randic-core-correction.md`, SHA-256 `470f1875bcbe2b24eff1acd0d06b0b2f666cdd4b757ea6db000b6ecead765f22`. Its bounded-average proof drops unused core edges. This note retains their original contribution, derives a new finite payment test and reconstructs the required scalar bound. The previously studied core `(kK_2) join K_2` motivates the obstruction, but its Randić calculation below is supplied explicitly; no harmonic inequality is imported.

Only this note was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, parameter search, source/core edit, compilation, publication, commit, contact or delegate was used. This remains a structured family result, with historical novelty unassessed and independent review required before promotion.

## 1. Exact mass and the unused original core contribution

Let z be a fractional perfect matching in C. Its loads are all one, and its mass is `n/2`. Put weight `1/n` on each cross edge and multiply the core matching by `1-b/n`; use zero on hub-internal edges. Each hub has load one, and each core vertex has total load `b/n+(1-b/n)=1`. Therefore

    F=N/2                                               (5)

exactly, including odd fractional-perfect cores and `b=n`.

Core vertex i has original degree `b+r_i`. Weighted Cauchy and AM-GM give

    U>=n/[2(b+q)]

for the used core contribution: the weighted geometric-degree sum is at most `n(b+q)/2`. Each unused coefficient `1-z_e` is nonnegative, their total is exactly E, and each original core-edge weight is at least `1/(b+K)`. Consequently the full core index satisfies the new finite refinement

    R_core>=n/[2(b+q)]+E/(b+K).                          (6)

No unused coefficient is also counted as used. This estimate does not delete an edge or recompute any graph degree.

At each hub, convexity of `x^(-1/2)` gives cross contribution at least `n/sqrt((b+q)(n+p_j))`. If `R_HH` denotes the exact original hub-internal contribution, then

    R>=n/[2(b+q)]+nP_H/sqrt(b+q)+R_HH+E/(b+K).          (7)

This is a finite bound using both used and unused original core weights.

## 2. Pay the virtual degree-one envelope explicitly

Define only a comparison expression, not an edited graph,

    Phi_1=n/[2(b+1)]+nP_H/sqrt(b+1)+R_HH.                (8)

When n is odd it need not describe any degree-one graph. The original hub degrees `n+p_j` stay fixed throughout this scalar comparison.

The exact reciprocal differences in (7)-(8) are

    1/(b+q)-1/(b+1)=-(q-1)/[(b+1)(b+q)],
    1/sqrt(b+q)-1/sqrt(b+1)
      =-(q-1)/[sqrt(b+1)sqrt(b+q)
                             (sqrt(b+1)+sqrt(b+q))].

Factoring `E=n(q-1)/2` proves the finite surplus certificate

    R>=Phi_1+E Lambda(q).                               (9)

Thus nonnegative Lambda pays the entire virtual degree-inflation loss. For `q=1`, E is zero and (9) gives `R>=Phi_1` regardless of the sign of Lambda. At fixed `b,K,P_H`, Lambda is nondecreasing as a scalar function of q; this is a statement about its formula, not a graph transformation changing q while fixing all other data.

Importantly, `P_H<=b/sqrt(n)` is the correct upper bound when estimating this loss. Replacing it by `b/sqrt(N-1)` would have the wrong direction for arbitrary hub graphs. The lower bound `P_H>=b/sqrt(N-1)` is used later only to lower-bound Phi_1 itself.

## 3. Two sufficient payment regimes

Since `q>=1`, equation (1) implies

    Lambda(q)>=1/(b+K)-1/(b+1)^2
                              -b/[sqrt(n)(b+1)^(3/2)]. (10)

Under (3), the last two terms have total at most `2/b^2`. Also `b+K<=b+b^2/4<=b^2/2` for `b>=4`, so the first term is at least `2/b^2`. This proves nonnegativity throughout (3).

This genuinely allows unbounded average degree. For example, cores may be disjoint unions of cliques of two different orders both tending to `b^2/4`, repeated enough times that `n>=b^3`. Every clique of order at least two is fractional-perfect, the maximum degree obeys (3) when the clique orders are at most `floor(b^2/4)+1`, and their average degrees grow with b. No regularity of the whole core is needed.

Another bound follows by using `sqrt(b+1)+sqrt(b+q)>=sqrt(b+q)`:

    Lambda(q)>=1/(b+K)
       -[1/(b+1)+2P_H/sqrt(b+1)]/(b+q).                (11)

When `n>=b^3`, the bracket is at most `3/b`. Therefore (4) implies Lambda is nonnegative. Unlike (3), this alternative may allow maximum core degree much larger than `b^2` when sufficient average unused mass is present. It is a sufficient payment test, not an optimal boundary or a claim that all its parameter values are graph-realizable.

## 4. A q-independent finite one-third bound once payment holds

Under `R>=Phi_1`, drop the nonnegative hub-internal contribution and use `p_j<=b-1`. Then

    R>=n/[2(b+1)]+nb/sqrt((b+1)(N-1))
      >=(N-b)/[2(b+1)]+(N-b)b/sqrt((b+1)N).             (12)

This expression has no remaining q. For completeness the finite scalar step is reconstructed. Put `x=b+1`. Expanding (12) and using `b/(2x)<=1/2` gives

    R>=N/(2x)+sqrt(Nx)-sqrt(N/x)
                           -1/2-b^2/sqrt(xN).         (13)

Writing `y=sqrt(x/N^(1/3))`, `w=1-1/y`, the exact identity

    y+1/(2y^2)-3/2=w^2(2y+1)/2>=w^2/2

and square completion yield

    N/(2x)+sqrt(Nx)-sqrt(N/x)
       >=(3/2)N^(2/3)-N^(1/3)-1/2.                   (14)

If `R>=(3/2)N^(2/3)`, the desired result already holds. Otherwise the cross part of (12), with `n>=N/2` and `b+1<=2b`, gives `R>=sqrt(Nb)/(2sqrt(2))`. This forces `b<18N^(1/3)`, so

    b^2/sqrt(xN)<=b^(3/2)/sqrt(N)<54sqrt(2).

Combining (13)-(14), then using (5), proves precisely (2). The constant is absolute and independent of q, K, b, n and the hub graph whenever the payment criterion holds.

The known family `n=t^3,b=t`, with a matching core and independent hubs, belongs to (3) for large even t. Its previously established deficit is asymptotic to `t~(2F)^(1/3)`. Thus the coefficient one in (2) is asymptotically sharp for this whole conditional family class. No new extremal construction or priority claim is made.

## 5. Obstruction to an unconditional virtual degree-one replacement

Unused credit does not justify `R>=Phi_1` for every fractional-perfect nonregular core. For integer `k>=1`, take

    C_k=(kK_2) join K_2,        b=1,

and add its one external hub joined to all core vertices, with no other vertices. Equivalently the whole graph is `(kK_2) join K_3`. The core has n=`2k+2` vertices, fractional perfect matching given by its blade edges and internal hub edge, and

    q=(5k+1)/(k+1)=5-4/(k+1),     K=2k+1.

The whole graph is fractional-perfect by (5), giving `F=(2k+3)/2`. Its `2k` blades have original degree four, and all three hub-like vertices have original degree `2k+2`. Exact original-edge counting gives

    R=k/4+3k/sqrt(2k+2)+3/(2k+2),
    Phi_1=(k+1)/2+sqrt(k+1).                           (15)

Their difference is `-k/4+O(sqrt(k))`, tending to minus infinity. One can certify the sign without numerical diagnostics: `3k/sqrt(2k+2)<3sqrt(k)`, and for `k>=256`, `3sqrt(k)<=3k/16`. Also `3/(2k+2)<1/2`. Dropping the negative virtual cross term then gives `R-Phi_1<-k/16<0`.

Thus even cores with average degree bounded below five can violate this virtual envelope by an unbounded amount. The growing maximum degree and internal hidden hubs matter. This does not contradict the accepted bounded-average one-third theorem, which never asserted `R>=Phi_1`; indeed the present example is far above the sharp leading regime because its actual index grows linearly while `F^(2/3)` grows sublinearly.

The obstruction shows why a payment condition or a different joint estimate is needed. It does not show the finite surplus lower bound (6) is optimal or rule out a universal one-third theorem for all complete joins by another proof.

## Validation and boundary

Self-review checked unused coefficient mass and positivity, no double counting, all original-degree denominators, Jensen direction, the exact factored Lambda, correct upper versus lower uses of hub reciprocal sums, sufficient criteria (3)-(4), the parity-free scalar envelope, exact full-graph mass, q-independent constants, and the explicit counterexample (15).

This provides a finite surplus refinement and a growing-average structured regime with the natural one-third correction, together with a precise boundary of the virtual degree-one comparison. It does not lower the universal accepted remainder exponent, solve arbitrary nonregular cores, assert deletion monotonicity, or establish historical novelty. Independent exact-source audit is required before promotion. Only this assigned note is delivered.
