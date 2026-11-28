# Greedy degree selection and a universal asymptotic additive bound

Written 2026-11-28. This symbolic branch proves a universal asymptotic statement:

    For every sequence of finite simple graphs with F->infinity,
    limsup [sqrt(8F)-H] <=13/2.                         (1)

Equivalently, `H>=sqrt(8F)-13/2-o(1)` uniformly as `F->infinity`, where `H` is ordinary harmonic index and `F` maximum fractional matching mass. This is not a universal finite constant `13/2` or 7 bound. It does not prove the proposed universal constant `31/8` or produce a counterexample to it.

The proof selects vertices by current maximum degree. Either their number stays bounded, in which case the complement's bounded degrees force `H` to grow linearly in `F`, or their number tends to infinity, in which case the weighted unused-edge budget gives an exact additive certificate converging to `13/2`.

The desired 31/8 dichotomy remains open. Exact-artifact independent review is pending. No originality or literature-priority claim is made.

## Scope and input

Only this note is written. The task is symbolic only: no numerical process, literature query, enumeration, solver, script, core edit, commit, publication, or subagent spawning is performed.

The directly read starting input was `overnight-harmonic-universal-route.md`, SHA-256 `5cb945485a9e3666ca91a26d105a486e7eaaf8d70db9a318d45605f38dc05345`. That note proves the sharp 31/8 bound for partitions with `b>=3`, selected original degrees at least `4b^2`, and complement internal maximum degree at most `b^2`. Its weighted core and external-charge estimates are restated below so that the new greedy argument and its exact boundary can be checked.

## 1. Greedy selection and its precise degree bounds

Assume first that the graph has at least five vertices. Begin with `A` empty. At each step put `b=|A|` and `B=V\A`, with the maximum degree of an empty graph defined to be zero.

Stop exactly when

    b>=5 and Delta(G[B])<=b^2-4b.                      (2)

If the stop rule has not been met, select a vertex of maximum current degree in `G[B]` and move it from `B` into `A`. Ties are arbitrary. This process terminates: if every vertex has been selected, then `b=n>=5` and the remaining maximum degree is zero, so (2) holds.

Let `b` be the terminal size. Then `b>=5` and

    Delta(G[B])<=b^2-4b.                              (3)

If `b>=6`, consider the last selection, when `b-1>=5` vertices had already been selected. At that point the algorithm had not stopped, so its chosen vertex had current degree strictly larger than

    (b-1)^2-4(b-1)=b^2-6b+5.

Degrees are integers; its current degree was at least

    L_b=b^2-6b+6.                                    (4)

Current maximum degrees cannot increase when a vertex is deleted. Every earlier selected vertex therefore had current degree at least this last chosen degree. Every original degree is at least the corresponding current degree. Hence all vertices in the terminal `A` have original degree at least `L_b`. This is the asserted minimum-original-degree bound, not a claim about their final induced degrees.

For `b=5` there was a forced initial phase, and (4) is not asserted. That case belongs to the bounded-size branch below. Graphs with fewer than five vertices have `F<=2` and cannot occur eventually in a sequence with `F->infinity`.

## 2. Restated weighted certificate

Fix the terminal partition. Start with an optimal fractional matching and zero its weights on edges meeting `A`. Its retained mass `P` on `E(B)` satisfies

    P>=F-b.

Write `m=e(B)` and `E=m-P>=0`; the symbol `E` here is a real excess-edge quantity. For `P>0`, split the full harmonic contribution `H_B` of `E(B)` into its used coefficients `z_e` and unused coefficients `1-z_e`. Weighted Cauchy and the endpoint capacities give

    H_B>=P/[b+1+E/P]+E/(b+Delta),
    Delta=Delta(G[B]).

Indeed the reciprocal Cauchy factor is at most `m+bP=(b+1)P+E`, while every unused core weight contributes at least `1/(b+Delta)`. Subtracting `P/(b+1)` and using a larger denominator for the negative correction gives

    H_B>=P/(b+1)
          +E[1/(b+Delta)-1/(b+1)^2].                 (5)

For `P=0`, the same weaker bound follows directly from `H_B>=m/(b+Delta)`; no division by zero is used. Under (3), (5) therefore yields

    H_B>=P/(b+1)
           +E[1/(b^2-3b)-1/(b+1)^2].                (6)

For selected minimum original degree `L>0`, the earlier cross-edge expansion and internal-hub credit give

    H_ext>=2b-(3e(A)+2b^2)/L-4bm/L^2
          >=2b-(7b^2-3b)/(2L)-4bm/L^2.               (7)

For clarity, the underlying scalar inequality is `1/(x+t)>=1/x-t/x^2`. At hub `u`, its cross edges contribute at least `2-2d_A(u)/d_u-2b/d_u-4m/d_u^2`. Adding actual internal-hub weights reduces their net loss to at most `3/L` per internal edge. Thus (7) uses original degrees throughout and does not suppose complete cross neighborhoods.

## 3. The excess coefficient is positive for every b>=100

For `b>=100`, set

    L=L_b=b^2-6b+6,
    t_b=4b/L_b^2,
    delta_b=1/(b^2-3b)-1/(b+1)^2-t_b,
    alpha_b=1/(b+1)-t_b,
    K_b=(7b^2-3b)/(2L_b).

Here every denominator is positive. We now prove explicitly, rather than relying only on a limit, that

    delta_b>0 and alpha_b>0 for b>=100.                (8)

First `L_b>=(47/50)b^2`, so

    t_b<=10000/(2209b^3)<5/b^3.

Second,

    1/(b^2-3b)-1/(b+1)^2
      =(5b+1)/[b(b-3)(b+1)^2]
      >=50000/(10201b^3),

because `b+1<=(101/100)b` and `b-3<=b`. Since

    50000/10201>10000/2209

is equivalent to `11045>10201`, this proves `delta_b>0`. Finally,

    alpha_b>=1/(2b)-5/b^3>0

for `b>=100`, proving (8).

Combining (6)-(7), using `m=P+E`, gives

    H>=alpha_b P+2b-K_b+delta_b E.

Using (8), `E>=0`, and `P>=F-b` proves the exact certificate

    H>=alpha_b F+2b-K_b-b alpha_b.                    (9)

This holds for every graph whose greedy terminal count is at least 100. No separate assumptions about matching support, cross neighborhoods, or extra core edges have been inserted.

## 4. Extracting the asymptotic additive constant

For any `alpha>0` and `F>=0`, completion of the square in `sqrt(F)` gives

    sqrt(8F)-alpha F<=2/alpha.

Consequently (9) implies

    sqrt(8F)-H<=C_b,
    C_b=2/alpha_b-2b+K_b+b alpha_b,     b>=100.        (10)

The limit in this certificate is exact:

    1/alpha_b=(b+1)/[1-4b(b+1)/L_b^2],
    1/alpha_b-(b+1)->0,
    b alpha_b->1,
    K_b->7/2.

The second line follows because `4b(b+1)/L_b^2=O(b^(-2))`, so multiplying the denominator correction by `b+1` gives `O(b^(-1))`. Substituting into (10),

    C_b->2+7/2+1=13/2.                               (11)

This is a bound depending on the greedy terminal count; (10) is not a finite universal 13/2 bound.

## 5. The bounded-count branch and uniform quantifiers

Suppose the terminal count is at most an integer `M>=5`. From the stop rule and the fact that each remaining vertex has at most `b` selected neighbors,

    d_G(v)<=b+Delta(G[B])<=b^2-3b<=M^2
       for every v in B.

Each retained matching edge therefore has original harmonic weight at least `1/M^2`. Its retained mass is at least `F-b>=F-M`, so

    H>=H_B>=(F-M)/M^2.                               (12)

This is valid even when the right side is negative. If `F->infinity` with `b<=M`, (12) makes `sqrt(8F)-H` tend to minus infinity. Thus a bounded greedy terminal count is harmless for (1).

To see uniformity without assuming any particular count sequence converges, fix `epsilon>0`. By (11), choose `M>=100` such that `C_b<=13/2+epsilon` for every `b>=M`. Those graphs satisfy the desired asymptotic bound by (10). The remaining graphs have `b<M`, and (12) with this fixed `M` makes their deficit at most `13/2+epsilon` once `F` is sufficiently large. Graphs with fewer than five vertices have bounded `F`. This proves (1) with the claimed uniform quantifiers.

The prior all-graph finite bound `185/6` remains a different assertion. This note does not replace it by 13/2, does not assert a universal finite 7 bound, and gives no explicit threshold in `F` for a chosen error tolerance.

## 6. What this says about the desired 31/8 dichotomy

The greedy algorithm proves a weaker universal dichotomy: bounded terminal count gives a direct linear-in-`F` estimate, while unbounded count gives the exact certificate (10) and asymptotic constant `13/2`. It does not guarantee the stronger partition needed for the sharp conditional 31/8 theorem.

The obstruction is visible in the parameters. Greedy stopping gives minimum selected original degree asymptotic to `b^2`, while the sharp conditional theorem used `4b^2`. The external loss in (7) consequently tends to `7/2` rather than `7/8`. The other two contributions to the optimized additive deficit are 2 and 1. This explains the proved `13/2`; it does not establish that any graph attains that value.

The missing factor four cannot be inferred from greedy stopping alone. For example, take `k>=6` disjoint stars, each with `k^2` leaves. Until every center is removed, the current maximum degree is `k^2`; the algorithm stops exactly after the `k` centers have been selected. Thus `b=k` and their original degrees are exactly `b^2`, not `4b^2`. This family has `F=k` and `H=2k^3/(k^2+1)`, so it is easily bounded and is not a counterexample to 31/8. It shows why the stronger conclusion needs an additional matching-mass or harmonic-cost argument.

The certificate also identifies a possible missing ingredient. The weighted reciprocal factor can retain the actual weighted cross volume rather than replace it by `bP`. If `ell_v` are retained loads, define

    w=(1/(2P))sum_{v in B}ell_v d_A(v),     P>0.

Then `0<=w<=b` and the same split gives

    H_B>=P/[1+w+E/P]+E/(b+Delta).                     (13)

Equation (13) is proved by using its exact cross term in the reciprocal factor; no new unproved inequality is needed. A selected vertex of degree less than `2P` contributes at most `d_u/(2P)` to this `w`, so intermediate-degree hubs may force `w<b` and increase the core cost. This is only an identified direction. This note does not show that its gain always pays the external loss difference between `7/2` and `7/8`, or turn it into the requested universal31/8 dichotomy.

## Validation and receipt

The exact stop condition, forced first five steps, integer last-selection bound, monotonicity of current maximum degree, original versus internal degrees, zero retained mass, positive excess coefficient, optimization over unrestricted nonnegative `F`, and bounded-count uniformity were checked symbolically. Independent review of this artifact is required before promotion.

Numerical/search diagnostic usage: **0 seconds**. Literature queries: **0**. No random seed, solver, enumeration, or numerical process was invoked. Seed: none. File reading, writing, and hashing are not numerical/search diagnostics. No proof of the universal31/8 bound, concrete obstruction to it, finite universal13/2 or7 bound, or publication novelty is claimed.
