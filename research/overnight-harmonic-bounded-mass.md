# Bounded fractional matching mass: an explicit harmonic compression theorem

Written 2026-11-28. This symbolic note proves a candidate structural reduction, pending independent exact-artifact review:

> Let a finite simple graph have maximum fractional matching mass `F`, and put `q=2F`. After deleting isolated vertices, it has an induced subgraph `G*` with the same fractional matching mass, with `H(G*)<=H(G)`, and with at most
>
>     B(q)=q+3q(q+1)[16q(q+1)]^q                    (1)
>
> vertices, for every integer `q>=1`.

The zero-edge case has `F=0` and is immediate. Thus bounded `F` really can be reduced to finitely many graphs for this lower-bound problem, by a proved compression step. Bounded `F` alone does not bound the original vertex count. The bound is extremely large and no finite verification has been performed.

This does not prove the universal finite `31/8` inequality or provide a counterexample. It gives a structural reduction for the outstanding bounded-mass range, independent of the candidate eventual finite theorem. No originality or literature-priority claim is made.

## Scope, plan, and inputs

Only this research note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical algorithm, scripts, core changes, publication, commits, queries, or new delegates were used. The parent owns independent audit and promotion. The configured project adapter is absent; no replacement instructions are created.

The plan is to protect a half-integral optimal matching support, locate all remaining vertices using a complementary fractional cover, average exact harmonic changes under deletion of an unprotected vertex, and use a finite degree-gap argument to force a valid deletion whenever too many unprotected vertices remain. The validation boundary is the symbolic proof below, not an executed enumeration.

The motivation is `overnight-harmonic-finite-frontier.md`, SHA-256 `8183cf5456e5bbbdb4dd4a14c0174b9b582143a2fcb3255f1cdd849d61ff1b46`, a candidate eventual finite theorem currently under separate review. Its conclusion is not assumed in the compression proof. Standard finite linear-programming duality and half-integrality of fractional matching and fractional vertex cover are the only general mathematical inputs; the needed forms are described next.

## 1. A protected support with only a bounded hub set exposed

The fractional matching linear program has edge variables `z_e>=0`, vertex-load constraints `sum_{e incident v}z_e<=1`, and objective `sum z_e`. Its dual is fractional vertex cover:

    minimize sum_v y_v,
    y_v>=0,    y_u+y_v>=1 on every edge.

Choose an extreme optimal fractional matching. Its positive support consists of pairwise vertex-disjoint edges of weight 1 and odd cycles whose edges have weight `1/2`. Every support vertex therefore has load exactly one. Write `W` for the support vertices. Then

    |W|=2F=q,                                      (2)

so `q` is an integer. In particular the support matching survives unchanged under deletion of any vertices outside `W`.

Choose also a half-integral optimal fractional cover, with `y_v in {0,1/2,1}`. By strong duality and complementary slackness, every vertex outside `W`, whose chosen matching load is zero, has `y_v=0`. Therefore every neighbor of such a vertex has cover value 1. Put

    U=V\W,    C={u:y_u=1},    c=|C|.

After discarding isolates, this proves

    C subset W,    c<=F<=q,
    U is independent,    every vertex of U has a nonempty neighborhood in C.
                                                               (3)

If `c=0`, then `U` is empty and the graph already has `q` vertices.

For completeness, the half-integral inputs are elementary extreme-point facts. In a fractional matching extreme point, a positive connected component cannot contain an even-cycle alternating perturbation or an unsaturated path perturbation. The remaining nonintegral components are odd cycles, whose saturated equations force weight `1/2`; integral components are isolated support edges of weight 1. For the cover, first restrict to `0<=y<=1` without increasing the optimum. On vertices strictly between zero and one, tight equations have the form `y_u+y_v=1`; a bipartite tight component admits an alternating perturbation and cannot determine an extreme point. A nonbipartite component forces all its values to `1/2`. These standard facts apply to finite graphs; no solver is invoked here.

Deleting any subset of `U` preserves `F`: the protected matching still has mass `F`, and vertex deletion cannot increase the optimum. The same `W,C` continue to certify (2)-(3) after each deletion.

## 2. Averaging deletion costs over an independent candidate set

Let `X` be a nonempty subset of `U`. For each hub `u in C` that has a neighbor in `X`, put

    t_u=|N(u) intersect X|>=1,
    k_u=d_u-t_u.

All degrees in this section are those in the graph before any deletion. For `v in X`, define

    D_v=H(G)-H(G-v).

A positive `D_v` is the desired harmonic decrease, and removing `v` preserves `F` by Section 1. Suppose every hub meeting `X` has degree at least

    d_u>=16(k_u+1)(c+1).                           (4)

We claim that

    sum_{v in X}D_v
      >=sum_{u:N(u) intersect X nonempty}
          2t_u[(k_u+1)/(d_u+c)^2-k_u/(d_u-1)^2]
      >0.                                         (5)

Here is the full edge accounting. Fix an edge `uw` with `w in X`; write `s_w=d_w`, so `1<=s_w<=c`. In the sum over all candidate deletions, its own deletion contributes the removed weight `2/(d_u+s_w)`. Deleting any of the other `t_u-1` candidate neighbors of `u` increases its harmonic weight by

    2/[(d_u+s_w-1)(d_u+s_w)].

No other candidate deletion affects this edge, because `X` is independent. Consequently its total net contribution is exactly

    2(k_u+s_w)/[(d_u+s_w-1)(d_u+s_w)].             (6)

Summing (6) over the `t_u` candidate edges at `u` gives at least

    2t_u(k_u+1)/(d_u+c)^2.                         (7)

Next consider an edge with neither endpoint in `X`. If deletion of `v` lowers `h` of its endpoint degrees, where `h` is 0, 1, or 2, its harmonic increase is

    2h/[(D-h)D],    D=d_x+d_y.

For an affected edge, all affected endpoints are hubs meeting `X`, and by (4) their degrees are large. Thus its denominator is positive and the increase is at most `2h/[(D-2)D]`. Charge one copy `2/[(D-2)D]` to each affected endpoint. Summing over `v in X`, a hub `u` receives exactly `t_u` possible endpoint charges for each of its `k_u` noncandidate neighbors. Since every such neighbor has original degree at least one,

    (D-2)D >=(d_u-1)(d_u+1)>=(d_u-1)^2.

The total charged increase at `u` is therefore at most

    2t_u k_u/(d_u-1)^2.                            (8)

Subtracting (8) from (7) and summing proves the weak inequality in (5). Edges with two affected endpoints have been charged twice, as required by their `h=2`; edges outside the affected set contribute zero. No graph edge is omitted.

To prove strict positivity of each bracket, it suffices that

    (d_u-1)^2
       >k_u[(d_u+c)^2-(d_u-1)^2]
       =k_u(c+1)(2d_u+c-1).                       (9)

Condition (4) ensures `d_u>=16`, `d_u>=c-1`, and

    (d_u-1)^2>d_u^2/2,
    k_u(c+1)(2d_u+c-1)
        <=3k_u(c+1)d_u<3d_u^2/16.

Thus (9) holds strictly. This proves (5), so at least one candidate `v` has `H(G-v)<H(G)` and unchanged `F`.

This averaging step does not claim that every outside vertex can be deleted, or that arbitrary edge/vertex deletion is monotone for `H`.

## 3. A degree-gap argument finds the candidate set

Fix `q=|W|` and `c>=1`. Define increasing positive integers

    T_0=q+1,
    T_{i+1}=16(c+1)(q+cT_i+1),    0<=i<c.         (10)

Suppose

    |U|>cT_c.                                     (11)

Every vertex of `U` has at least one hub neighbor, so `|U|<=sum_{u in C}d_u`. Hence some hub has degree greater than `T_c`. The `c` disjoint intervals

    (T_0,T_1], (T_1,T_2], ..., (T_{c-1},T_c]

cannot all contain hub degrees: the hub above `T_c` occupies none, leaving only `c-1` hubs. Choose an empty interval `(T_i,T_{i+1}]`. Put

    S={u in C:d_u>T_{i+1}},
    X={v in U:N(v) subset S}.

The set `S` is nonempty. Every hub outside `S` has degree at most `T_i`, by the empty-interval choice. At most `cT_i` vertices of `U` have a neighbor outside `S`; consequently `|U\X|<=cT_i`.

For any `u in S`, the number of its neighbors outside `X` is at most

    k_u<=q-1+cT_i.

But its degree satisfies

    d_u>T_{i+1}=16(c+1)(q+cT_i+1)
        >=16(c+1)(k_u+1).                         (12)

In particular `d_u>k_u`, so `u` has a candidate neighbor. Thus `X` is nonempty, its active hubs are precisely `S`, and (4) holds. Section 2 supplies a deletion preserving `F` and strictly decreasing `H`.

Repeatedly perform such a deletion while (11) holds. The protected support and cover stay fixed, and each deletion lowers vertex count, so the process terminates with

    |V(G*)|<=q+cT_c,    F(G*)=F(G),
    H(G*)<=H(G).                                   (13)

The initial isolate deletions have zero effect. Any nontrivial compression step has strict harmonic decrease.

## 4. Closed bound and consequence for a bounded-mass conjecture

For `c>=1`, put `A=16c(c+1)`. The linear recurrence (10) has solution

    T_c=A^c(q+1)
          +16(c+1)(q+1)(A^c-1)/(A-1)
        <3(q+1)A^c.                               (14)

The last bound uses `16(c+1)/(16c(c+1)-1)<=32/31<2`. Thus a sharper version of (1) is

    |V(G*)|<=q+3c(q+1)[16c(c+1)]^c.               (15)

Since `c<=q`, (1) follows. Its size is of order `q^(O(q))`; no tower of exponents is required by this coarse argument. The case `c=0` was already handled.

For any positive integer `Q`, every graph with `2F<=Q` can therefore be replaced by one with at most `B(Q)` vertices, with the same `F` and no larger `H`. The function in (1) increases on positive integers. Consequently:

> Any counterexample to `H>=sqrt(8F)-31/8` with `2F<=Q` has a counterexample on at most `B(Q)` vertices.

This is a proved finite reduction, not an assertion that the original bounded-mass graph class is finite. It applies to disconnected graphs as well; neither connectedness nor a vertex-count bound is assumed at the start.

If the separately audited eventual finite theorem above `F_0=16*10000^4` is accepted, taking the integer `Q=2F_0` reduces the remaining universal finite conjecture to a finite graph check on at most `B(Q)` vertices. That number is far beyond a practical enumeration. This note performs no such check and does not infer the conjecture from finiteness.

A small direct regime is also immediate: every graph with an edge has `H>=1`, since the edges incident to a maximum-degree vertex of degree `D` each have harmonic weight at least `1/D`. Hence graphs with `F<=5/2` satisfy the proposed `31/8` inequality strictly (`sqrt(20)<39/8`); the edgeless case also satisfies it. No wider small-mass interval is claimed here.

## Validation and remaining barrier

Self-review checked the optimal half-integral support cardinality, complementary-slackness direction, exposed hub set, preservation of the primal optimum after every deletion, independence and nonempty neighborhoods of unprotected vertices, the exact candidate-edge average, double-endpoint charges on internal hub edges, denominator positivity, the strict bracket inequality, interval count, nonempty candidate set, recurrence solution, and uniform fixed-`Q` reduction.

The structural obstacle to a finite reduction has been addressed by a concrete compression lemma. What remains is a strong lower envelope on the compressed graphs or a much sharper structural classification; their finite but enormous number is not a practical proof strategy. Universal finite `31/8`, the actual extremal structure, and novelty remain unresolved. Independent exact-artifact review is required before promotion. Only this note is delivered; numerical/search usage remains **0 seconds**, queries **0**.
