# Finite frontier: the sharp constant holds above an explicit threshold

Written 2026-11-28. This symbolic note proves a candidate eventual finite theorem, pending independent exact-artifact review:

> Every finite simple graph with maximum fractional matching mass
>
>     F>=16*10000^4
>
> satisfies the strict inequality
>
>     H>sqrt(8F)-31/8.                              (1)

Here `H=sum_{uv in E(G)}2/(d_u+d_v)` uses original graph degrees. This removes the error term above a coarse explicit threshold. It does not prove the universal finite `31/8` inequality below that threshold, classify extremal graphs, or supply a counterexample. No originality claim is made.

## Scope, plan, and inputs

Only this note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical algorithm was needed, and no scripts, core changes, commits, publication, queries, or new delegates were performed. The parent owns independent review and promotion. The project adapter is absent; no replacement instructions are created.

The plan is to retain square-reciprocal information in the individual-degree charge, use explicit stability only to delimit a finite region, prove monotonicity in the two defect variables throughout that region, and check the resulting scalar inequality. The validation boundary is the symbolic chain below, with independent exact-source reconstruction still required.

Direct source inputs from the same research chain:

- `overnight-harmonic-degree-dichotomy.md`, SHA-256 `971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`, independently reviewed PASS, for the exact greedy certificate.
- `overnight-harmonic-quantitative-stability.md`, SHA-256 `a5c39a7b5fb4db1e8c0703d9194fbba82dbd4ceeb2a41a1460a7a13f90ae4b94`, candidate awaiting its own audit when this task began. Its needed stability bounds are explicitly reconstructed in Section 1; its theorem is not an assumption.
- `overnight-harmonic-effective-cross-volume.md`, SHA-256 `5ebd4063ecac0518df8eda10cd4bbf308abca2349e673250beb58acd626ea215`, subsequently independently reviewed PASS for the asymptotic theorem. No asymptotic-to-finite inference is used here.

## 1. Finite stability region and the exact input inequalities

Use the greedy partition: move a maximum-current-degree vertex into `A` until

    b=|A|>=5,    Delta(G[B])<=b^2-4b,    B=V\A.

For terminal `b>=6`, all selected original degrees satisfy `d_u>=L=b^2-6b+6`. Let `P` be the retained mass of an optimal fractional matching after removing its weights on edges meeting `A`. Put `m=e(B)`, `E=m-P`, and let `ell_v` be the retained loads. Then `F-b<=P<=F` and `E>=0`. When `P>0`, define

    w=(1/(2P))sum_{v in B}ell_v d_A(v),   a=b-w.

The used/unused coefficient split and the individual-degree external charge are

    H_B>=P/[1+w+E/P]+E/(b+Delta),                  (2)

    H_ext>=2b-2b sum_{u in A}1/d_u
          -sum_{uv in E(A)}K_0(d_u,d_v)
          -4m sum_{u in A}1/d_u^2,                 (3)
    K_0(x,y)=2/x+2/y-2/(x+y).

Weighted Cauchy gives (2) because its reciprocal factor is at most `m+Pw`; unused coefficients sum to `E`. For (3), expand each cross-edge reciprocal at its hub degree, use `sum_{v in N(u) intersect B}d_v<=b d_u+2m`, and credit the actual internal-hub harmonic contribution. In particular,

    H_ext>=2b-K-4bm/L^2,
    K=(7b^2-3b)/(2L).                              (4)

We will use the following explicit region for graphs with `D=sqrt(8F)-H>=0` and terminal `b>=10000`:

    (3/2)b^2<=P<=(5/2)b^2,
    0<=a<=36,
    0<=E/P<=6 sqrt(b),
    m<=16b^(5/2).                                  (5)

Here is a finite reconstruction of those bounds. The reviewed greedy certificate is

    H>=alpha F+2b-K-b alpha,
    alpha=1/(b+1)-4b/L^2.

For `b>=100`, `L>=(47/50)b^2`, `4b/L^2<=5/b^3`, `1-2/b<=b alpha<=1`, and `K<4`. Set `x=sqrt(F)/b` and `p=P/b^2`. The condition `D>=0` gives

    (1-2/b)x^2+2-5/b<=sqrt(8)x.

It follows first that `x<4`, and then that `(x-sqrt(2))^2<=37/b`. Therefore

    |p-2|<=43/sqrt(b),
    3/2<=p<=5/2,    H<=5b.

The unused term of (2) gives `E<=5b^3`, hence `m<=6b^3`; (4) then gives `H_ext>=2b-34`. Using `sqrt(8)x-2<=x^2<=p+1/b`,

    H_B/(pb)<=1+24/b.

Set `v=w/b`, `e=E/(Pb)`, `z=1/b`. Equation (2) implies

    f:=1/(v+e+z)+e<=1+24/b.                       (6)

Initially `e<=10/3<4`. Since `v<=1`,

    f>=1+(e^2+ez-z)/(1+e+z),
    e^2/(1+e+z)<=25/b.

The initial denominator bound by 6 gives `e<13/sqrt(b)`, which for `b>=10000` improves the denominator to `1+e+z<6/5`. Thus `e^2<=30/b` and `e<=6/sqrt(b)`. Furthermore,

    f>=1-z+(1-v)/(1+e+z)^2
      >=1-1/b+(25/36)(1-v),

so `1-v<=36/b` and `a<=36`. Finally `E=ePb<=15b^(5/2)` and `m<=16b^(5/2)`. This proves every assertion in (5), including `P>0`, without using a limiting theorem.

## 2. A sharper finite individual-degree charge

Put `t=2P` and

    c_u=(1/(2P))sum_{v in N(u) intersect B}ell_v,
    h_u=(1-c_u)/L.

The load constraints give `0<=c_u<=min(1,d_u/t)` and `sum c_u=w`. Consequently

    1/d_u<=1/t+h_u,
    1/d_u^2<=1/t^2+h_u(1/L+1/t).                  (7)

For `d_u>=t`, both left-side excesses over the base terms are nonpositive. For `d_u<t`, the first follows from

    1/d_u-1/t=(1-d_u/t)/d_u<=(1-c_u)/L;

multiply its left side by `1/d_u+1/t<=1/L+1/t` for the second. These inequalities retain the square-reciprocal scale at `2P`, rather than reverting to the greedy minimum `L` for every vertex.

In reciprocal variables the kernel is `k(r,s)=2r+2s-2rs/(r+s)`. Both partial derivatives lie in `[0,2]`. Thus (7) yields

    K_0(d_u,d_v)<=3/t+2h_u+2h_v.

Summing over at most `b(b-1)/2` internal hub edges, each hub incident to at most `b-1`, shows that the first two losses in (3) total at most

    (7b^2-3b)/(2t)+(4b-2)sum h_u
      <=7b^2/(4P)+4ba/L.

The second inequality in (7) and `sum h_u=a/L` give

    4m sum 1/d_u^2
       <=bm/P^2+4ma/L^2+2ma/(LP).

Combine these with (2)-(3) and `b+Delta<=b^2-3b`:

    H>=Q(a,E),                                    (8)

    Q(a,E)=P/[b+1-a+E/P]+E/(b^2-3b)+2b
       -7b^2/(4P)-4ba/L
       -b(P+E)/P^2
       -4(P+E)a/L^2-2(P+E)a/(LP).

All parameters here are finite, with `P` fixed while varying the two defect variables. For an actual graph in (5), the denominator `b+1-a+E/P` is positive.

## 3. Both defects increase the lower certificate in the stability region

Fix the actual `P,E` from (5), and vary `a` between zero and its actual value. The denominator in (8) is at most

    b+1+E/P<=b+1+6sqrt(b)<(11/10)b.

It remains positive because `a<=36` and `b>=10000`. Therefore

    partial Q/partial a
       =P/[b+1-a+E/P]^2
           -4b/L-4m/L^2-2m/(LP)
       >=150/121-5/b-110/b^(3/2)>0.                (9)

To check the losses: `4b/L<=5/b`; `m<=16b^(5/2)` gives `4m/L^2<=80/b^(3/2)` and `2m/(LP)<=24/b^(3/2)`, so rounding their sum to 110 is valid. At `b>=10000` the losses in (9) are less than 1, whereas `150/121>1`. Hence

    Q(a,E)>=Q(0,E).

At `a=0`, vary `E` downward to zero. Its derivative is

    partial Q(0,E)/partial E
      =-1/[b+1+E/P]^2+1/(b^2-3b)-b/P^2
      >=3/b^3-4/(9b^3)>0.                         (10)

Indeed `1/(b^2-3b)>=1/b^2+3/b^3`, `1/(b+1)^2<=1/b^2`, and `P>=(3/2)b^2`. No stability condition is needed for the intermediate nonnegative values of `E` in (10). It follows that

    H>=Q(a,E)>=Q(0,0)
      =P/(b+1)+2b-b(7b+4)/(4P).                   (11)

This monotonicity is the finite structural gain: the core cost pays for both loss terms without discarding a residual error. The minimizing scalar tuple is only a relaxation; graph realization of it is not assumed.

## 4. The remaining scalar bound has a positive finite margin

For `b>=10000` and `(3/2)b^2<=P<=(5/2)b^2`, define

    R=P/(b+1)+2b-b(7b+4)/(4P)
          +31/8-sqrt(8(P+b)).

Put `P_0=2b^2+3b+2` and `delta=P_0-P`. The exact AMGM gap gives

    R=G+7/8+1/(b+1)-b(7b+4)/(4P),
    G=[sqrt(P+b)-sqrt(2)(b+1)]^2/(b+1).

If `b(7b+4)/(4P)<=7/8`, then immediately `R>=1/(b+1)>0`. In the other case,

    b(7b+4)/(4P)-7/8
      =(7delta-13b-14)/(8P)>0,                    (12)

so `delta>0`. Also

    G=delta^2/[(b+1)(sqrt(P+b)+sqrt(2)(b+1))^2]
      >=delta^2/(10b^3).                           (13)

For the denominator bound, `sqrt(P+b)<(8/5)b`, `sqrt(2)(b+1)<(3/2)b`, and `b+1<=(101/100)b`; their product bound is `(101/100)(31/10)^2 b^3<10b^3`. These follow directly from `P<=(5/2)b^2` and `b>=10000`.

In (12), `P>=(3/2)b^2` and positivity of the numerator give an upper bound with denominator `12b^2`. Thus, putting `k=delta/b`, (12)-(13) yield

    R>= [k^2/10-7k/12+13/12]/b
               +14/(12b^2)+1/(b+1).

The bracket is strictly positive for every real `k`, since

    k^2/10-7k/12+13/12
       =(1/10)(k-35/12)^2+67/288>0.               (14)

Therefore `R>0` in every case. Equations (11)-(14) prove

    H>sqrt(8(P+b))-31/8>=sqrt(8F)-31/8              (15)

whenever `D>=0` and `b>=10000`. The final inequality uses `F<=P+b`.

## 5. Explicit threshold and remaining universal boundary

Put `M=10000` and assume `F>=16M^4`. If `D<0`, (1) is immediate. If `D>=0` but the greedy terminal count were at most `M`, all original degrees in `B` would be at most `M^2`; hence

    H>=(F-M)/M^2.

With `y=sqrt(F)>=4M^2`, this and `D>=0` would imply

    y^2-M<=sqrt(8)M^2 y<3M^2 y,

contrary to `y(y-3M^2)>=4M^4>M`. Thus `b>M`, and (15) applies. Graphs with fewer than five vertices have `F<=2`, so do not appear above the threshold. This completes the proof of (1).

The universal finite conjecture is now reduced, by this route, to the range `F<16*10000^4`. This is a bounded matching-mass range, not a finite list of graphs: the number of vertices need not be bounded by `F`. No enumeration claim or finite verification is implied. A counterexample, if one exists, must lie below this threshold; none is supplied here.

## Validation and handoff

Self-review checked the finite stability hypotheses, original degrees, positivity along the defect-variable intervals, reciprocal-square inequality, kernel derivative and incidence factors, both monotonicity signs, the positive-numerator condition before changing the denominator in (12), the exact completed square, the direction `F<=P+b`, strictness, and the explicit bounded-count exclusion. No asymptotic estimate is substituted for a finite step.

The result is pending independent exact-artifact audit. Only this research note is delivered; no core or public artifact is changed. Numerical/search diagnostic usage remains **0 seconds**, literature queries **0**. Universal finite `31/8` below the threshold and publication novelty remain unresolved.
