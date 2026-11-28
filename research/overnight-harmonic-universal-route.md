# A weighted matching route and a sharp conditional degree criterion

Written 2026-11-28. This symbolic branch does not prove the universal bound `H>=sqrt(8F)-31/8` and finds no counterexample to it. It proves a different sufficient condition that permits arbitrary core edges and nonuniform core-to-hub neighborhoods:

> If a finite simple graph has a set `A` of `b>=3` vertices such that every original degree in `A` is at least `4b^2` and the maximum internal degree in `G-A` is at most `b^2`, then
>
>     H>sqrt(8F)-31/8.

Here `H` is ordinary harmonic index and `F` is maximum fractional matching mass. The constant is least possible even within this degree-defined class, since the previous private-leaf sequence belongs to it and its deficit tends to `31/8`.

The result is a conditional theorem, not a claim that every graph admits the required partition. Its proof uses weighted matching mass plus the harmonic contribution of the unused fractional edge weights. This additional contribution pays for an error involving extra edges inside the complement. Exact-artifact independent review is pending; no originality, literature priority, or universal extremal classification is claimed.

## Scope and inputs

Only this note is written. The assignment is symbolic only: no numerical process, search, literature query, script, core edit, commit, publication, or subagent spawning is performed.

The preceding family theorem and its independent review were read directly. Source hashes at 2026-11-28T08:31:54Z were:

- `overnight-harmonic-family-extension.md`: `852649324bf825fed45c084439d96facee1f84e2af9faf4385d8b0880bb813ce`.
- `overnight-harmonic-family-extension-review.md`: `b6266896f27a604e4ffbd153d2bcafb914179cdbaf8819ca582968a8c27a69fb`.
- `overnight-harmonic-finite-envelope.md`: `472ef2b424312967e926d5895e162987839d81f883f307bd5a277a77836d914c`.

The plan is to retain an arbitrary fractional matching outside a proposed hub set, split each core edge's harmonic weight into its used and unused fractions, and combine that exact split with a reciprocal expansion on cross edges. Unlike the earlier family proof, no deletion of satellites or completion of core neighborhoods is assumed.

## 1. A weighted core lemma with an excess-edge budget

Let `A` be any set of `b>=1` vertices, and put `B=V\A`. All degrees throughout are original graph degrees unless explicitly labeled internal. Write

    Delta=max_{v in B} d_B(v),   m=e(B).

Use `Delta=0` if `B` is empty. Each vertex of `B` has at most `b` neighbors in `A`, so its original degree is at most `b+Delta`.

Let `z` be any feasible fractional matching supported on `E(B)`, of mass `P`. Define

    E=m-P>=0.

The letter `E` in this note is a real excess-edge quantity, not the graph edge set. It is nonnegative because every fractional edge weight is at most one. Let `H_B` be the full original harmonic contribution of `E(B)`.

If `P>0`, write `ell_v` for the retained loads. Weighted Cauchy gives

    sum_{uv in E(B)} z_uv 2/(d_u+d_v)
      >= P^2/T,
    T=(1/2)sum_{v in B}ell_v d_v
      <=(1/2)sum_{v in B}ell_v d_B(v)+bP
      <=m+bP=(b+1)P+E.

The last inequality uses `ell_v<=1`, hence `(1/2)sum ell_v d_B(v)<=m`. The unused fractional part of every core edge has harmonic weight at least `1/(b+Delta)`. Its total coefficient is exactly `sum(1-z_uv)=E`. Consequently

    H_B >= P/[b+1+E/P]+E/(b+Delta).                    (1)

Subtracting `P/(b+1)` yields the exact useful form

    H_B >= P/(b+1)
       +E[1/(b+Delta)
           -1/((b+1)(b+1+E/P))].                     (2)

This is the step that retains information lost by keeping only the weighted Cauchy term. In particular, if `Delta<=b^2`, then

    H_B >= P/(b+1)+E/[b(b+1)^2].                      (3)

Indeed the bracket in (2) is at least

    1/[b(b+1)]-1/(b+1)^2=1/[b(b+1)^2].

For `P=0`, no division by `P` is used. Instead `E=m` and directly

    H_B>=E/(b+Delta)>=E/[b(b+1)]
                        >=E/[b(b+1)^2]

when `Delta<=b^2`. Thus (3) holds also at `P=0`. The weaker bound `H_B>=P/(b+1)` follows more generally from (2) whenever `Delta<=b^2+b+1`; the stronger surplus in (3) is what will pay for the external error below.

Nothing in (1)-(3) requires the retained matching to be integral or perfect, the internal graph on `B` to be a matching, or the hub neighborhoods of different core vertices to coincide.

## 2. An external charge using original degrees

Suppose all vertices of `A` have original degree at least `L>0`. Let `r_u=d_A(u)` and `m_A=e(A)`. For positive `x` and nonnegative `t`,

    1/(x+t)>=1/x-t/x^2.

For a fixed `u in A`, apply this with `x=d_u` to its edges into `B`. If `q_v=d_A(v)<=b`, then

    sum_{v in N(u) intersect B}d_v
      =sum(q_v+d_B(v))
      <=b d_u+2m.

Therefore the cross-edge contribution at `u` is at least

    2-2r_u/d_u-2b/d_u-4m/d_u^2.                      (4)

The edges inside `A` have not been included in (4). Adding their actual harmonic contributions combines the term `-2sum r_u/d_u` edge by edge. An edge `uv` inside `A` has resulting loss

    2/d_u+2/d_v-2/(d_u+d_v)<=3/L.                     (5)

To verify (5), its left side is decreasing in each positive argument, so its maximum on `d_u,d_v>=L` occurs at `d_u=d_v=L` and equals `3/L`.

Let `H_ext` denote the contribution of all edges with at least one endpoint in `A`. Summing (4), adding the internal contributions through (5), and using `d_u>=L` gives

    H_ext>=2b-(3m_A+2b^2)/L-4bm/L^2.                  (6)

There is no degree ordering assumption and no modification of any graph degree. The bound can be negative on some inputs; it is then valid but uninformative.

In particular, if `L>=4b^2`, then `m_A<=b(b-1)/2` implies

    H_ext>=2b-7/8+3/(8b)-m/(4b^3).                   (7)

The constant `7/8` is the combined worst allowed cross-edge loss and internal-hub loss after crediting the actual internal harmonic contribution. Discarding all internal-hub contributions would lose that coefficient.

## 3. A general certificate and the sharp conditional theorem

Before specialization, (1) and (6) give the following certificate for any proposed `A`, any retained fractional matching of positive mass `P`, and `E=m-P`:

    H >= P/[b+1+E/P]+E/(b+Delta)
                +2b-(3m_A+2b^2)/L-4bm/L^2.           (8)

It applies to arbitrary core edges and arbitrary cross neighborhoods. It does not require `A` to be the set of all vertices above a degree threshold.

Now assume the sufficient conditions stated at the start: `b>=3`, every degree in `A` at least `4b^2`, and `Delta<=b^2`. Start with an optimal fractional matching in the whole graph and zero its weights on edges meeting `A`. The retained mass satisfies

    P>=F-b,                                          (9)

because the removed mass is at most the sum of the `b` hub capacities. Set `E=m-P` as above. Combining (3) and (7), including the separately proved `P=0` case, yields

    H >= [1/(b+1)-1/(4b^3)]P
          +2b-7/8+3/(8b)
          +E[1/(b(b+1)^2)-1/(4b^3)].                 (10)

The final bracket is nonnegative, since `4b^2>=(b+1)^2` for `b>=1`. Put

    alpha_b=1/(b+1)-1/(4b^3)>0,
    B_b=2(b+1)+1/(b+1)+3/(8b)+1/(4b^2).

Using (9) in (10) and discarding its nonnegative excess term gives

    H+31/8 >= alpha_b F+B_b.                          (11)

This replacement remains valid if `F-b<0`; it uses only positivity of `alpha_b` and the proved inequality (9).

It remains to check `alpha_b B_b>2` for `b>=3`. Since

    3/(8b)>=1/[3(b+1)],

we have `B_b>=2(b+1)+4/[3(b+1)]`. Hence

    alpha_b B_b-2
      >=[5b^3-9b^2-11b-5]/[6b^3(b+1)^2]
       =[(b-3)(5b^2+6b+7)+16]/[6b^3(b+1)^2]
       >0.                                           (12)

All factors used in this multiplication are positive. Applying the arithmetic-geometric mean inequality to (11) proves

    H+31/8 >=2sqrt(alpha_b B_b F)>sqrt(8F).

Graphs satisfying the degree criterion have edges and therefore `F>0`, justifying the strict final inequality. This proves the conditional theorem without any numerical checks.

## 4. Scope, sharpness, and the remaining universal step

The hypotheses differ substantially from a matching-core construction. Inside `B`, edges may form arbitrary graphs of maximum internal degree at most `b^2`; fractional matching support may contain odd cycles; the retained loads may be unequal or zero; and each core vertex may meet a different subset of `A`. Edges among the vertices outside the old matching core are not ruled out. All of these are handled by (1)-(3), not by a smoothing or edge-deletion assertion.

The previously proved sharp sequence has `b` clique hubs, a completely joined core of `a=4b^2` vertices forming disjoint edges, and one private leaf at each hub. Take the clique hubs as `A`. Their original degrees are `a+b>=4b^2`, while every internal degree in `B` is at most 1. Thus the sequence satisfies the criterion for all `b>=3`, and

    sqrt(8F)-H ->31/8.

The private-leaf kernel certificate from the preceding notes also gives full rank `r=2F` and `2sqrt(r)-H ->31/8`. Consequently the constant in this conditional theorem cannot be reduced. The degree-defined class contains graphs beyond the preceding matching-core family, but this fact does not imply that it contains all graphs with large additive deficit.

The missing universal step is precise: one would need to prove that a graph violating the desired 31/8 bound either admits a set `A` satisfying these two degree inequalities, or satisfies the bound by a separate argument. No such dichotomy is proved here. There is no assertion that the internal maximum-degree condition follows from fractional matching extremality.

For example, an `n`-vertex regular graph need not admit such a partition at all: if it is `d`-regular and `|A|=b`, then `d>=4b^2` together with `Delta(G-A)<=b^2` would require `d-b<=b^2`, impossible for `b>=1`. Regular graphs themselves satisfy a simple strong bound through `H=n/2` and `F<=n/2`; their failure to admit the partition shows only that partition existence is not a universal graph fact.

## 5. Why weighted Cauchy alone does not finish the route

The split into used and unused fractional weights is necessary for this certificate. Keeping only its first term gives `H_B>=P/(b+1+E/P)`, which deteriorates as extra core edges increase `E`. The unused weights supply `E/(b+Delta)`, producing the positive surplus in (3). Discarding that surplus would leave the negative `-E/(4b^3)` in (10) uncontrolled.

Likewise, replacing the degree criterion by an unrestricted claim that internal core edges may simply be deleted is invalid. The earlier exact family-boundary example with two core vertices, 42 hubs inducing a matching, and one universal satellite already demonstrates that adding permitted edges and changing their endpoint degrees can lower the harmonic index. A general reduction needs a quantified budget such as (1)-(8), not an unproved global monotonicity rule.

The sufficient conditions are not claimed necessary. The cases `b=1,2`, larger internal degrees, or less separated hub degrees are not included in the sharp conditional theorem here. Equation (8) remains available with its stated hypotheses, but no additional conclusion for those cases is asserted.

## Validation and receipt

The analytic checks cover the decomposition `H_B=sum z h+sum(1-z)h`, nonnegative excess `E`, the separate zero-retained-mass case, all reciprocal denominators, the original-degree cross expansion, internal-hub credit, the sign when replacing `P` by `F-b`, and the exact product bound (12). Independent review of this source is still required before promotion.

Numerical/search diagnostic usage: **0 seconds**. Literature queries: **0**. No solver, enumeration, random seed, or numerical process was invoked. Seed: none. File reads, writing, and hashing do not constitute numerical/search diagnostics. No universal 31/8 theorem, outside-family counterexample, or publication novelty is claimed.
