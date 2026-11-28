# Effective cross volume and the sharp universal asymptotic deficit

Written 2026-11-28. This symbolic note proves the following candidate theorem, pending independent exact-artifact review:

> For every sequence of finite simple graphs with maximum fractional matching mass `F->infinity`,
>
>     limsup [sqrt(8F)-H] <=31/8.

Here `H=sum_{uv in E(G)}2/(d_u+d_v)` uses original graph degrees. Equivalently, for every positive epsilon there is a threshold beyond which `H>=sqrt(8F)-31/8-epsilon` for every graph. The previously established private-leaf construction has deficit tending to `31/8`, so this asymptotic coefficient is sharp. This does not prove the finite all-graph inequality with constant `31/8`, or give an explicit threshold. No originality or literature-priority claim is made.

## Scope, plan, and inputs

Only this note is written. There are no numerical processes, literature queries, scripts, core edits, commits, publication, or new delegates. Numerical/search usage is **0 seconds**, queries **0**, seed none. The parent owns independent review and any promotion.

The investigation follows four steps: retain the exact weighted cross volume; prove stability of any sequence with nonnegative deficit; use that stability to sharpen the individual-degree external charge; close the uniform asymptotic bound. The real validation boundary is a symbolic proof, checked here algebraically and handed off for independent reconstruction. No runtime or numerical evidence is substituted for it. The configured project adapter is absent; this bounded existing project assignment proceeds under the parent's scope. A separate task graph, plan file, or quality receipt is not created because this delegate owns only the specified research note.

Direct inputs:

- `overnight-harmonic-degree-dichotomy.md`, SHA-256 `971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`. Its universal asymptotic `13/2` and exact greedy certificate received independent PASS; the present proof uses its exact certificate, rather than assuming the proposed `31/8` result.
- `overnight-harmonic-universal-route.md`, SHA-256 `5cb945485a9e3666ca91a26d105a486e7eaaf8d70db9a318d45605f38dc05345`, for the used/unused split and individual-degree external charge.

The necessary estimates and all new limiting arguments are stated below.

## 1. Partition, matching, and exact input estimates

For a graph on at least five vertices, start with `A` empty. Repeatedly move a maximum-current-degree vertex from `B=V\A` to `A` until

    b=|A|>=5,   Delta(G[B])<=b^2-4b.                 (1)

The process terminates. If its terminal count `b>=6`, every selected vertex has original degree at least

    L_b=b^2-6b+6.                                   (2)

Indeed the last selected vertex had integer current degree greater than `(b-1)^2-4(b-1)`, and earlier selected current maximum degrees were no smaller. Original degrees dominate selection-time degrees.

Take an optimal fractional matching of the original graph and zero its edge weights meeting `A`. Let `P` be the retained mass, `ell_v` its loads in `B`, `m=e(B)`, and `E=m-P`. Then

    F-b<=P<=F,   E>=0,   0<=ell_v<=1,
    sum_{v in B}ell_v=2P.                           (3)

For `P>0`, put

    w=(1/(2P))sum_{v in B}ell_v d_A(v),   0<=w<=b.

The exact used/unused coefficient split gives

    H_B>=P/[1+w+E/P]+E/(b+Delta).                   (4)

To verify the part depending on `w`, weighted Cauchy has reciprocal factor

    T=(1/2)sum ell_v d_v
      <=m+(1/2)sum ell_v d_A(v)=m+Pw.

Its used part is at least `P^2/T`; the unused coefficients sum to `E` and each has harmonic weight at least `1/(b+Delta)`. This proves (4). Without retaining `w`, the same argument implies

    H_B>=P/(b+1)
      +E[1/(b+Delta)-1/(b+1)^2]>=P/(b+1)            (5)

under (1). The case `P=0` in (5) follows directly from nonnegativity, without division.

Write `H_ext=H-H_B`. A second exact input is the individual-degree charge

    H_ext>=2b-2b sum_{u in A}1/d_u
        -sum_{uv in E(A)}K(d_u,d_v)
        -4m sum_{u in A}1/d_u^2,                    (6)

where

    K(x,y)=2/x+2/y-2/(x+y).

The function `K` is decreasing in each positive argument, so `K(x,y)<=3/L` if both arguments are at least `L`. For completeness, at `u in A`, the reciprocal inequality `1/(x+t)>=1/x-t/x^2` bounds its cross-edge contribution below by

    2-2d_A(u)/d_u-2b/d_u-4m/d_u^2.

Here `sum_{v in N(u) intersect B}d_v<=b d_u+2m`. Add the actual harmonic contribution of edges inside `A`; their resulting loss is exactly the kernel sum in (6). In particular, (2) gives

    H_ext>=2b-(7b^2-3b)/(2L_b)-4bm/L_b^2.           (7)

Finally the previous degree-dichotomy note proves, for every terminal `b>=100`,

    H>=alpha_b F+2b-K_b-b alpha_b,                 (8)
    alpha_b=1/(b+1)-4b/L_b^2>0,
    K_b=(7b^2-3b)/(2L_b),
    b alpha_b->1,   K_b->7/2.

Its proof absorbs the last term of (7) into the positive excess coefficient in (5). We use (8) only to locate the leading scale. For terminal `b<=M`, the same source gives

    H>=(F-M)/M^2,                                  (9)

since every original degree in `B` is at most `M^2`.

## 2. Leading-scale stability

Consider any sequence of graphs such that

    F->infinity,   D=sqrt(8F)-H>=0.                 (10)

All following limits refer to this sequence. If a bounded subsequence of terminal counts existed, (9) would contradict (10). Thus `b->infinity`, and (8) applies eventually. Set `x=sqrt(F)/b`. Dividing (8) and `H<=sqrt(8F)` by `b` gives

    (b alpha_b)x^2+2-K_b/b-alpha_b <=sqrt(8)x.      (11)

Because `b alpha_b->1`, this quadratic inequality first bounds `x`. Every convergent subsequence of `x` has limit `x_*>=0` satisfying

    x_*^2+2<=sqrt(8)x_*,
    (x_*-sqrt(2))^2<=0.

Therefore the full bounded sequence satisfies

    F/b^2->2,   P/b^2->2,   H/b->4.                (12)

The middle assertion follows from (3); the last follows by squeezing between (8) and (10). In particular `P>0` eventually. There is no assumption that `P` is integral or that all core loads are one.

## 3. Weighted stability forces almost all hubs to the useful degree scale

The unused part alone gives `H>=H_B>=E/(b+Delta)`. By (1) and (12),

    E=O(b^3),   m=P+E=O(b^3).                      (13)

Consequently (7) implies `H_ext>=2b-O(1)`. Combining this with `H/b->4`,

    limsup H_B/b<=2.                               (14)

Define the bounded quantities

    v=w/b in [0,1],   e=E/(Pb)>=0.

Boundedness of `e` follows from (12)-(13). Using `b+Delta<=b^2-3b` in (4),

    H_B/b >= (P/b^2)/[1/b+v+e]
                +(P/b^2)e/[1-3/b].                (15)

Take any convergent subsequence `(v,e)->(v_*,e_*)`. The sum `v_*+e_*` cannot be zero, because then the first term of (15) tends to infinity, contrary to (14). Equations (12), (14), and (15) imply

    1/(v_*+e_*)+e_*<=1.

But `v_*<=1` gives

    1/(v_*+e_*)+e_*
       >=1/(1+e_*)+e_*
       =1+e_*^2/(1+e_*)>=1.

Equality requires `e_*=0` and then `v_*=1`. All convergent subsequences have this same limit, so

    w/b->1,   E=o(b^3),   m=o(b^3).                (16)

To translate weighted volume into hub degrees, write

    w=sum_{u in A}c_u,
    c_u=(1/(2P))sum_{v in N(u) intersect B}ell_v
        <=min(1,d_u/(2P)).

The first bound uses the total load `2P`; the second uses `ell_v<=1` and at most `d_u` neighbors. Fix any `eta in (0,1)`, and call a hub bad if `d_u<(1-eta)2P`. Every bad hub has `1-c_u>eta`; hence

    number of bad hubs <=(b-w)/eta=o(b).            (17)

Every good hub has degree at least `(1-eta)2P`, asymptotic to `4(1-eta)b^2`. Every bad hub still obeys the original lower bound `L_b~b^2`. This distinction, rather than an assertion that every hub has degree at least `4b^2`, is enough.

## 4. The external loss improves from 7/2 to 7/8

Continue with fixed `eta`. From (17), (2), and (12),

    b sum_{u in A}1/d_u
       <= b^2/[(1-eta)2P]+b o(b)/L_b,

so its limsup is at most `1/[4(1-eta)]`. Since `eta` is arbitrary,

    limsup 2b sum_{u in A}1/d_u<=1/2.              (18)

For edges whose two hubs are good, monotonicity of `K` gives kernel at most `3/[(1-eta)2P]`. There are at most `b(b-1)/2` such edges. Edges with a bad endpoint number at most `b o(b)=o(b^2)` and each has kernel at most `3/L_b`. Therefore

    limsup sum_{uv in E(A)}K(d_u,d_v)
       <=3/[8(1-eta)].

Letting `eta` decrease to zero gives the bound `3/8`. Also (16) and (2) imply

    4m sum_{u in A}1/d_u^2<=4mb/L_b^2=o(1).        (19)

Insert (18)-(19) and the kernel bound into (6). Along every sequence (10),

    H_ext>=2b-7/8-o(1).                            (20)

All exceptional hubs have been charged: they contribute `o(1)` both to the reciprocal sum and to the kernel sum because their number is `o(b)` and their original degrees remain at least `L_b~b^2`.

## 5. Closing the sharp asymptotic theorem

Use (5), (3), and (20):

    H >=(F-b)/(b+1)+2b-7/8-o(1)
      =F/(b+1)+2(b+1)-31/8+1/(b+1)-o(1)
      >=sqrt(8F)-31/8-o(1),                        (21)

where the last step is arithmetic-geometric mean. Thus every sequence satisfying (10) has `limsup D<=31/8`.

For the uniform all-graph quantifiers, if the claimed theorem were false, some positive epsilon would admit graphs with `F` arbitrarily large and `D>31/8+epsilon`. Choosing such graphs with `F->infinity` gives a sequence satisfying (10), contradicting (21). Graphs with negative deficit already satisfy every positive additive bound. This proves the stated universal asymptotic theorem.

The sharp sequence, already proved in the cited research chain, consists of `b` clique hubs, `a=4b^2` vertices inducing `a/2` disjoint core edges, complete core-to-hub adjacency, and one private pendant leaf at each hub. It has

    F=a/2+b,
    H=a/[2(b+1)]+2ab/(a+2b+1)
           +b(b-1)/[2(a+b)]+2b/(a+b+1)
      =4b-23/8+O(1/b),
    sqrt(8F)=4b+1+O(1/b).

Its deficit tends to `31/8`. These sharpness calculations are inherited from the prior source chain, rather than a new numerical search.

## Validation and remaining boundary

Self-review checked: bounded versus unbounded terminal counts; original rather than induced degrees; positivity of retained mass before defining `w`; the leading-scale quadratic and boundedness of `x`; boundedness before subsequence extraction; exclusion of a zero denominator in (15); equality in the limiting scalar inequality; bad-hub counts for each fixed eta; their incident-edge kernel charge; the order of eta and graph limits; and the uniform contradiction quantifiers. The matching may be fractional with arbitrary support, and every graph edge is accounted for.

This supplies the requested structural improvement: near-extremality forces effective cross volume to saturate, which promotes almost all selected original degrees from the greedy `b^2` scale to the useful `4b^2` scale. It is not repeated coarse constant tuning.

Independent exact-artifact review is still required before promotion. The finite all-graph `31/8` inequality is unresolved by this proof; it also gives no effective convergence rate, full extremal classification, or novelty result. No public artifact was changed. The only delivered file is this research note; parent review/publication state remains external to this branch.
