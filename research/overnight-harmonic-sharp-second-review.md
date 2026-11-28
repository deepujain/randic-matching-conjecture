# Second independent audit: sharp asymptotic harmonic deficit

Written 2026-11-28. **Verdict: PASS for the stated universal asymptotic theorem.** I found no mathematical gap in the exact artifact audited below. This is an independent symbolic audit, not formal verification, human peer review, or a literature novelty assessment. I did not use the other reviewer's verdict as evidence.

## Exact scope and sources

The audited source is `overnight-harmonic-effective-cross-volume.md`, SHA-256:

`5ebd4063ecac0518df8eda10cd4bbf308abca2349e673250beb58acd626ea215`.

I also read and reconstructed its greedy certificate from `overnight-harmonic-degree-dichotomy.md`, SHA-256:

`971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`.

Both hashes were checked directly. The target restates the necessary cross-edge estimate; I reconstructed it below rather than treating its earlier source chain as an additional unexamined theorem. The plan was to check the finite inputs, challenge fractional support and limiting arguments, account for every exceptional hub edge, and independently check sharpness. Only this review file is written. No numerical process, search, literature query, source edit, publication, or new delegate was used. Numerical/search usage: **0 seconds**; seed: none.

The theorem under review is: for finite simple graphs with harmonic index `H` and maximum fractional matching mass `F`, every sequence with `F->infinity` satisfies

    limsup (sqrt(8F)-H)<=31/8.

The proof does not establish the finite inequality with constant `31/8`, an explicit error rate, a classification of all sharp sequences, or originality.

## 1. Finite inputs reconstructed

The forced first five greedy selections ensure termination even when the stopping polynomial is initially negative. If the terminal count `b>=6`, immediately before the last selection the remaining maximum degree exceeds

    (b-1)^2-4(b-1)=b^2-6b+5.

Its integer value is at least `L=b^2-6b+6`. Maximum induced degree cannot increase under vertex deletion, and original degrees dominate selection-time degrees, so every selected vertex has original degree at least `L`. This reasoning does not require degrees inside the final selected set to be large. The exceptional `b=5` case is correctly confined to the bounded-count branch.

Let `z_e` be an optimal fractional matching, restricted to edges inside the complement `B`. Deleting weights meeting `A` removes at most the sum of the loads at `A`, at most `b`; double counting edges inside `A` only weakens that upper bound. Thus `F-b<=P=sum z_e<=F`. Every coefficient satisfies `0<=z_e<=1`, loads `ell_v<=1`, and `sum ell_v=2P`. There is no integral matching or saturated-support assumption here.

For the used harmonic contribution, weighted Cauchy gives

    sum_{uv in E(B)} z_uv 2/(d_u+d_v)>=P^2/T,
    T=(1/2)sum_{v in B}ell_v d_v.

Because `sum ell_v d_B(v)<=sum d_B(v)=2m`,

    T<=m+(1/2)sum ell_v d_A(v)=m+Pw.

Each unused coefficient has harmonic weight at least `1/(b+Delta)`, so their total contribution is at least `(m-P)/(b+Delta)`. This establishes the target's exact weighted inequality (4) for arbitrary fractional support.

Replacing `w` by `b` and using `1/(q+t)>=1/q-t/q^2` with `q=b+1` gives the target's inequality (5). Its excess coefficient is nonnegative under the stopping rule, since `b+Delta<=b^2-3b<(b+1)^2`. For `P=0` it follows directly from the unused contribution. No zero retained mass enters a quotient later: the leading stability proves `P~2b^2` first.

For completeness, the individual external charge is also correct. At a selected vertex `u`, put `q=d_A(u)`. The cross-edge contribution is at least

    2(d_u-q)/d_u-(2/d_u^2)sum_{v in N(u) intersect B}d_v.

The latter degree sum is at most `b(d_u-q)+2m<=bd_u+2m`, giving

    2-2q/d_u-2b/d_u-4m/d_u^2.

Summing counts each cross edge exactly once. Adding actual harmonic contributions inside `A` changes the internal-edge loss to

    K(x,y)=2/x+2/y-2/(x+y).

Both partial derivatives of `K` are negative for positive arguments; `K(L,L)=3/L`. The resulting bound is exactly target (6), and its minimum-degree corollary is target (7). Negative scalar lower bounds on individual cross edges are harmless because the reciprocal inequality remains valid.

The greedy input absorbs the `m=P+E` term using

    delta=1/(b^2-3b)-1/(b+1)^2-4b/L^2.

For `b>=100`, `L>=(47/50)b^2` implies `4b/L^2<=10000/(2209b^3)`, whereas the difference of the first two reciprocals is at least `50000/(10201b^3)`. The former constant is smaller: `11045>10201` is the equivalent cross-multiplied comparison. Therefore `delta>0`. Also `alpha=1/(b+1)-4b/L^2>0`, `b alpha->1`, and `K_b->7/2`. This verifies the exact certificate used to obtain leading stability; the sharper theorem is not assumed in that input.

For terminal `b<=M`, every original degree in `B` is at most `b+Delta<=M^2`. Hence the retained matching contribution gives `H>=(F-M)/M^2`. This also holds if the right side is negative. Graphs of order less than five have bounded `F` and cannot affect an infinite-mass sequence.

## 2. Leading stability and compactness

Consider any sequence with `F->infinity` and nonnegative deficit. If its terminal counts failed to tend to infinity, there would be a subsequence with `b<=M` for one fixed `M`. The preceding linear bound contradicts `H<=sqrt(8F)` on that subsequence. Thus `b->infinity` as needed.

Set `x=sqrt(F)/b`. The exact certificate gives target (11):

    (b alpha)x^2+2-K_b/b-alpha<=sqrt(8)x.

Since the leading coefficient tends to one and the other coefficients stay bounded, this bounds nonnegative `x` uniformly. Every accumulation point satisfies `(x-sqrt(2))^2<=0`. Compactness then forces convergence of the full sequence, not merely a selected subsequence. Consequently `F/b^2->2`; `0<=F-P<=b` gives `P/b^2->2`. The certificate and the assumed harmonic upper bound squeeze `H/b->4`.

No step requires a bound on the number of vertices or a limiting graph, and none invokes a convergence rate that has not been proved.

## 3. Excess stability is noncircular

The unused contribution alone bounds `E<=H(b+Delta)=O(b^3)`. Together with `P=O(b^2)` this first yields `m=O(b^3)`, not yet `o(b^3)`. The coarse external estimate then loses only `O(1)`, since `bm/L^2=O(1)`. Thus `limsup H_B/b<=2` follows independently of the sharper external estimate.

Now `v=w/b` belongs to `[0,1]`, and `e=E/(Pb)` is bounded and nonnegative. Along any convergent subsequence, target (15) gives

    H_B/b >= (P/b^2)/(1/b+v+e)
                 +(P/b^2)e/(1-3/b).

The limiting denominator cannot vanish: its positive numerator tends to two, which would contradict the established finite limsup. For a positive limiting denominator the inequality yields

    1/(v_*+e_*)+e_*<=1.

Since `v_*<=1`, the left side is at least

    1/(1+e_*)+e_*=1+e_*^2/(1+e_*).

Therefore `e_*=0`, after which the original inequality forces `v_*=1`. Every convergent subsequence has that limit, establishing `w/b->1` and `E=o(b^3)`. Then `m=P+E=o(b^3)` because `P=O(b^2)`. In particular, no use of `m=o(b^3)` occurs before it is proved.

## 4. Exceptional hubs and their incident edges

The identity `w=sum_{u in A}c_u` interchanges finite sums. For each hub,

    c_u=(1/(2P))sum_{v in N(u) intersect B}ell_v
       <=min(1,d_u/(2P)).

The first bound uses total load; the second uses the capacity `ell_v<=1`, rather than an assertion that loads equal one. For fixed `eta>0`, each hub of degree less than `(1-eta)2P` loses more than `eta` from `c_u=1`. Because total loss is `b-w=o(b)`, the number `r` of such hubs is `o(b)`.

All hubs, including these exceptions, still have degree at least `L~b^2`. Thus their reciprocal contribution obeys `br/L=o(1)`. The other hubs give

    limsup 2b sum 1/d_u<=1/[2(1-eta)].

There are at most `br=o(b^2)` edges inside `A` with an exceptional endpoint, even if every exceptional hub is adjacent to every other hub. Each has kernel at most `3/L`, so their total loss is `o(1)`. Good-good edges number at most `b(b-1)/2`; their kernel is at most `3/[(1-eta)2P]`. Hence

    limsup sum_{uv in E(A)}K(d_u,d_v)<=3/[8(1-eta)].

Finally `4m sum 1/d_u^2<=4mb/L^2=o(1)`. These bounds account for all edges in the external index; the cross edges at exceptional hubs were already included in the exact external charge.

The order of limits is legitimate: fix `eta`, take limsup along the graph sequence, and only then let `eta` decrease to zero. Uniform control of the exceptional set in a varying `eta` is unnecessary. This gives limsup external loss at most `1/2+3/8=7/8`, equivalently target (20) with a sequence-dependent vanishing error.

## 5. Closing constant, uniform quantifiers, and sharpness

Combining the core and external estimates gives

    H >= F/(b+1)+2(b+1)-31/8+1/(b+1)-o(1)
      >= sqrt(8F)-31/8-o(1).

The algebraic constant is correct: replacing `(F-b)/(b+1)` introduces `-1+1/(b+1)`, and replacing `2b` by `2(b+1)-2` introduces another `-2`; together with `-7/8` these give `-31/8`. AM-GM applies because `b+1>0` and `F>=0`.

Although the vanishing error was derived along an arbitrary sequence with nonnegative deficit, the uniform theorem follows. Failure for some fixed positive epsilon would provide arbitrarily large `F` with deficit greater than `31/8+epsilon`. Choosing a sequence of such graphs contradicts the preceding conclusion. Graphs with negative deficit already satisfy the desired lower bound. Thus there is no subsequence-quantifier gap or unsupported uniform error estimate.

I independently checked the stated sharp family. Its `a=4b^2` core vertices are paired; its `b` hubs form a clique; every hub joins every core vertex and has one private leaf. A perfect matching consists of core pairs and hub-leaf pairs, so `F=(a+2b)/2`. Core, hub, and leaf degrees are respectively `b+1`, `a+b`, and `1`. Summing the four edge types gives exactly the displayed formula in the target. Its core term is `2b-2+O(1/b)`, cross term `2b-1+O(1/b)`, clique term `1/8+O(1/b)`, and leaf term `O(1/b)`. Therefore `H=4b-23/8+O(1/b)`, whereas `sqrt(8F)=4b+1+O(1/b)`. The deficit tends to `31/8`, verifying sharpness of the asymptotic additive constant.

## Disposition and limitations

The exact target passes this second independent audit. The substantive mechanism is that nonnegative deficit forces the retained fractional matching to see almost every selected hub, thereby raising almost every selected degree to approximately `4b^2`; the initially weaker greedy degree bound pays for the remaining exceptional hubs. That improvement is justified rather than assumed.

No blocking correction is requested. The integrator may promote the specifically stated asymptotic result subject to its separate artifact and literature checks. This verdict does not extend to the finite all-graph `31/8` inequality, effective thresholds, originality, or publication readiness. No paper, repository status, or public claim was edited by this review.
