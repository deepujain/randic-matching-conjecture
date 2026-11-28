# An exact additive constant for a matching-core hub family

Written 2026-11-28. This bounded analytical branch establishes an exact finite-family result, rather than another coarse improvement to the all-graph constant:

    H(G) > sqrt(8F(G))-31/8

for the family defined below. The constant `31/8` is the least constant valid throughout this family, because a connected nonsingular sequence approaches equality. The family allows arbitrary graphs among the hubs and arbitrary neighborhoods for any number of independent satellite vertices. This does not establish the same bound for all finite simple graphs, or rule out larger obstructions outside the family. Exact-artifact independent review is pending; no originality or publication-priority claim is made.

## Family and result

Choose integers `b>=1` and even `a>=b^2+1`. Let `C` be a core of `a` vertices inducing `a/2` disjoint edges. Let `U` be `b` hub vertices inducing an arbitrary simple graph `R`. Add every edge between `C` and `U`. Finally add any finite independent set `S` of satellite vertices, with arbitrary edges between `S` and `U`. There are no other edges. Isolated satellites are allowed and immaterial.

Write `H` for ordinary harmonic index and `F` for maximum fractional matching mass. Then

    F <= a/2+b,                                          (1)
    H >= h_0(a,b),                                       (2)
    h_0(a,b)=a/[2(b+1)]+2ab/(a+2b)
             +b(b-1)/[2(a+b-1)],
    h_0(a,b) > 2sqrt(a+2b)-31/8.                         (3)

Together these give the stated finite bound. The proof also shows that, after removing all satellites, completing the hub clique strictly decreases `H` whenever a hub edge was missing. Thus clique hubs are the exact minimizer of `H` for fixed `a,b` among the satellite-free members. The matching bound (1), rather than a claim that the satellite-free member has the same `F`, connects this minimization to the additive deficit.

## 1. Fractional matching upper bound

For any feasible fractional matching, at most `a/2` mass lies on the disjoint core edges. Every other edge meets `U`, and summing the `b` hub capacities bounds its mass by `b`. Therefore `F<=a/2+b`, proving (1). This bound holds for every hub graph and every satellite neighborhood, including fractional rather than only integral matchings.

## 2. Arbitrary satellites cannot improve the harmonic minimum

This is an explicit comparison of two graphs with their own degrees. It is not an assertion that arbitrary vertex or edge deletion is monotone for harmonic index.

For hub `i`, let `r_i` be its degree inside `R`, let `s_i` count its satellite neighbors, and put

    D_i=a+r_i+s_i.

Every core vertex has degree `b+1`, and each nonisolated satellite has degree at most `b`. The total contribution of all core-to-hub and satellite-to-hub edges incident with hub `i` is at least

    2(a+s_i)/(D_i+b+1)
      =2-2(r_i+b+1)/(D_i+b+1).

These external edges are counted once when summed over hubs. The contribution of the edges inside `R` is exactly `sum_{ij in E(R)}2/(D_i+D_j)`. Hence the total harmonic index outside the core matching is bounded below by

    L(D)=2b-2sum_i(r_i+b+1)/(D_i+b+1)
               +sum_{ij in E(R)}2/(D_i+D_j).            (4)

Consider `L` as a function of real `D_i>=a+r_i`, keeping `R` fixed. The assumption `a>=b^2+1` ensures `a>=b+1`. Consequently `D_j>=a>=b+1`, and

    partial L/partial D_i
      =2(r_i+b+1)/(D_i+b+1)^2
        -2sum_{j in N_R(i)}1/(D_i+D_j)^2
      >=2(b+1)/(D_i+b+1)^2 > 0.                       (5)

Thus `L(D)>=L(a+r)`. At `D_i=a+r_i`, the right side of (4) is exactly the contribution outside the core matching in the graph with all satellites removed: every external neighbor is then a core vertex of degree `b+1`. The core matching contribution `a/[2(b+1)]` is the same in both graphs. Therefore

    H(G) >= H(G-S).                                    (6)

There is no restriction on `|S|`, its degree distribution, or the overlap of its hub neighborhoods. This rules out an improvement through private leaves, universal singleton neighbors, or mixed satellite neighborhoods inside the stated family, once their matching contribution is accounted for using (1).

## 3. Completing the hub clique decreases H

Work now in the satellite-free graph. Suppose `i,j` are nonadjacent hubs, with degrees `d_i,d_j` before their edge is added. Since that edge is missing,

    a<=d_i,d_j<=a+b-2.

Adding it decreases the harmonic weight of each existing core edge incident with hub `i` by

    2/[(d_i+b+1)(d_i+b+2)].

There are `a` such edges at each endpoint, so these core-to-hub edges alone lose at least

    4a/[(a+2b-1)(a+2b)]

in total. The new edge contributes at most `1/(a+1)`. All other existing edge contributions weakly decrease. Finally,

    4a(a+1)-(a+2b-1)(a+2b)
      =(a-2b)(3a+2b)+5a+2b > 0,                       (7)

because `a>=b^2+1>=2b`. Therefore the loss already exceeds the new edge's contribution, and the total harmonic index strictly decreases. If `b=1` there are no missing hub edges to consider. Repeating the argument proves

    H(G-S) >= H(K_b join (a/2)K_2)=h_0(a,b).           (8)

The displayed formula for `h_0` counts core matching edges, cross edges, and clique edges using degrees `b+1` and `a+b-1`. Equations (6) and (8) prove (2).

## 4. A finite envelope with constant 31/8

Set

    u=b+1>=2,   z=sqrt(a+2b)>=u,
    A=(7u^2-13u+6)/2.

The condition `z>=u` is exactly `a>=b^2+1`. Rewrite the first two terms of `h_0` as

    a/[2(b+1)]+2ab/(a+2b)
      =z^2/(2u)+2u-3+1/u-4(u-1)^2/z^2.

For the clique term,

    b(b-1)/[2(a+b-1)]
      =(u-1)(u-2)/[2(z^2-u)]
      >=(u-1)(u-2)/(2z^2).

All denominators are positive. Combining gives the useful rational lower envelope

    h_0(a,b) >= z^2/(2u)+2u-3+1/u-A/z^2.              (9)

It remains to prove that the right side is greater than `2z-31/8`. Subtract `2z-31/8` and multiply by `2uz^2>0`. With

    v=z-2u,   B=7u/4+2,

the resulting numerator is

    N=z^2v^2+Bz^2-u(7u^2-13u+6)
     =z^2v^2+B(z+2u)v+21u^2-6u.

Completion of the square yields

    N >=21u^2-6u-B^2(z+2u)^2/(4z^2).

Since `z>=u`, the squared ratio `(z+2u)^2/z^2` is at most 9. Hence

    N >=21u^2-6u-(9/4)(7u/4+2)^2
      =(903/64)u^2-(87/4)u-9
      =(903/64)(u-2)^2+(555/16)(u-2)+63/16
      >0.                                             (10)

This proves (3) for every allowed integer pair, without an asymptotic or numerical qualification. Equations (1)-(3) now imply

    H(G)>2sqrt(a+2b)-31/8>=sqrt(8F(G))-31/8.

The condition on `a` is part of the theorem's scope. The argument does not silently extend it to smaller cores or arbitrary graphs with a small vertex cover.

## 5. Sharpness within the family, with exact rank

Take `a=4b^2`, make the hubs a clique, and attach one private pendant leaf to each hub. There are `a` core vertices, `b` hubs, and `b` leaves, so `n=a+2b`. The core edges together with all hub-to-private-leaf edges form a perfect matching. Thus

    F=n/2=a/2+b.

The exact harmonic index is

    H=a/[2(b+1)]+2ab/(a+2b+1)
       +b(b-1)/[2(a+b)]+2b/(a+b+1).                   (11)

Its terms, for `a=4b^2`, give

    H=(2b-2)+ (2b-1)+1/8+O(1/b)
     =4b-23/8+O(1/b),
    sqrt(8F)=sqrt(4a+8b)=4b+1+O(1/b).

Therefore `sqrt(8F)-H ->31/8`. The strict finite bound and this sequence together prove that `31/8` is the least constant valid throughout the family.

The adjacency matrix has full rank for this sequence; more generally it has full rank with private leaves and any hub graph. In the order core, hubs, leaves, it is

    [ M  J  0 ]
    [ Jt R  I ]
    [ 0  I  0 ],

where `M` is the invertible adjacency matrix of the disjoint core edges and `J` is the all-ones core-to-hub matrix. If this matrix annihilates `(x,y,t)`, the leaf equations force `y=0`, then the core equations `Mx+Jy=0` force `x=0`, and the hub equations force `t=0`. Hence

    rank(G)=n=a+2b=2F.

In particular the same sequence gives `2sqrt(rank(G))-H ->31/8`. The graphs are connected. This is an exact kernel certificate, not a numerical rank estimate. Full rank is claimed for the private-leaf members, not for every satellite arrangement in the wider family.

## Relation to previous evidence and remaining boundary

The preceding `overnight-harmonic-finite-envelope.md` proves the all-graph constant `185/6` and obtains the lower obstruction `31/8` with universal singleton neighbors. The result here proves that the same obstruction is best possible throughout the explicit matching-core family above, and realizes it with nonsingular graphs. It supplies no stronger all-graph lower obstruction and no all-graph upper constant near `31/8`.

The matching-plus-join construction is related to the published Bıyıkoğlu construction already attributed in the prior notes, [MATCH 96 (2026), 1097-1099](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf). No fresh priority or literature audit is performed here. Neither the elementary private-leaf modification nor this class-restricted envelope is claimed original.

The remaining mathematical boundary is structural: a graph outside this family can have core edges beyond a matching, core vertices with different hub neighborhoods, or edges among satellites. This proof does not show that such graphs can be transformed into a member without lowering their additive deficit. That reduction would need its own proof before drawing a global extremal conclusion.

## Scope, validation, and diagnostic receipt

The assignment writes only this research note. No core changes, script, commit, publication, or subagent spawning were performed. The proof was checked algebraically at the displayed boundaries: satellite degrees, recomputed comparison degrees, hub-edge cost, the condition `a>=b^2+1`, positivity of every divided quantity, and the exact adjacency kernel. Independent review of this artifact remains pending.

New deterministic numerical/search budget reserved: at most 30 seconds. Actual numerical/search usage: **0 seconds**; no process, enumeration, solver, or random seed was invoked. Seed: none. File reads, writing, and hashing are not numerical/search diagnostics. The previous assignment's conservative one-second charge is separate.

The input `overnight-harmonic-finite-envelope.md` was read directly at the start of this continuation; its then-current SHA-256 was `472ef2b424312967e926d5895e162987839d81f883f307bd5a277a77836d914c`. The degree-prefix input remained `dbad06a3b22e27bd3a0a3bacdff61bc3244621b5e502450d046e03fc3536e5e0`. This note's proof is self-contained apart from the definitions of harmonic index, fractional matching, and adjacency rank.
