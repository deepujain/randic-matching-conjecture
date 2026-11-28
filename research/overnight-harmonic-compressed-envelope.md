# A regular-component core envelope and exact barriers to generic simplification

Written 2026-11-28. This symbolic note proves a candidate finite `31/8` theorem for a broader structured class, pending independent exact-artifact review:

> Partition the graph into a core `R` of size `a`, a hub set `C` of size `b>=1`, and independent satellites `I`. The core is a disjoint union of positive-degree regular graphs, with maximum internal degree `K`. Every core vertex is adjacent to every hub. The graph inside `C` and the neighborhoods of satellites inside `C` are arbitrary; no other edges occur. If
>
>     a>=b+K,
>
> then `H>sqrt(8F)-31/8`.

The core may contain odd cycles, dense regular graphs, and components with different regular degrees. No parity condition on `a` is imposed. This extends the earlier matching-core theorem; it is not a universal reduction from compressed graphs. The constant remains sharp in this class through its matching-core subfamily.

Two exact examples below show why protected support alone does not justify deleting extra core edges or completing outside neighborhoods. They are barriers to those comparison rules, not counterexamples to the conjectured inequality.

## Scope, plan, and sources

Only this note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical algorithm, scripts, core edits, publication, commits, queries, or new delegates were performed. Parent review and promotion remain separate. The project adapter is absent; no replacement instructions are created.

The plan is to retain a fractional-perfect regular core, compare its degree classes with a virtual degree-one envelope while holding every hub degree fixed, apply the accepted scalar envelope with its parity restriction removed explicitly, and record exact failures of proposed generic simplifications.

Direct sources in the same research chain:

- `overnight-harmonic-bounded-mass.md`, SHA-256 `71582bf893b1d6c5909f8ecb0c8855531bd6fb8954b825af0241bc7b5281d944`, independently reviewed PASS, for the protected half-integral support and one-valued cover hubs.
- `overnight-harmonic-family-extension.md`, SHA-256 `852649324bf825fed45c084439d96facee1f84e2af9faf4385d8b0880bb813ce`, independently reviewed PASS, for the degree-one scalar envelope under `a>=b+1`. Its algebraic use for odd `a` is justified in Section 3 below.

## 1. Fractional matching mass and protected support

Write the regular core components as `R_j`, with `a_j` vertices and internal degree `k_j>=1`; thus `sum a_j=a` and `K=max k_j`. The assignment `z_e=1/k_j` on each internal edge of `R_j` saturates every core vertex and has total mass `a/2`. Hence the core has fractional matching mass exactly `a/2`, even if `a` is odd.

Putting cover value `1/2` on the core, value 1 on the hubs, and value 0 on the satellites gives a feasible fractional vertex cover. Consequently the full graph satisfies

    F<=a/2+b.                                      (1)

If the satellites contain distinct private witnesses, one for each hub, the union of core fractional matching and the `b` witness edges attains equality. A half-integral optimum may then be chosen on the core; together with those witness edges it protects exactly `a+2b=2F` vertices, with disjoint support edges and odd cycles. Other satellites are outside that support and adjacent only to the one-valued cover hubs.

Without such witnesses, equality in (1) is not assumed. The theorem only needs the upper bound. None of the comparisons below is asserted to preserve the actual optimum `F`; they are explicit harmonic lower envelopes combined with the fixed upper bound (1).

## 2. Lowering regular degree classes while holding hub degrees fixed

Let hub `i` have `r_i` neighbors among the hubs and `s_i` satellite neighbors. Its original degree is

    D_i=a+r_i+s_i.

A core vertex in `R_j` has original degree `b+k_j`. Hence the portion of the exact harmonic index that depends on the internal regular degrees is

    sum_j a_j[k_j/(2(b+k_j))
                    +sum_{i in C}2/(D_i+b+k_j)].  (2)

All satellite and hub-edge terms are independent of the `k_j`. In particular every `D_i` stays fixed in the following scalar comparison; the number of core vertices adjacent to it remains `a`.

For real `x in [1,k_j]`, differentiate the bracket in (2):

    d/dx [x/(2(b+x))+sum_i2/(D_i+b+x)]
      =b/[2(b+x)^2]-sum_i2/(D_i+b+x)^2
      >=b[1/(2(b+x)^2)-2/(a+b+x)^2]>=0.           (3)

The first inequality uses `D_i>=a`. The second follows from `a>=b+K>=b+x`, so `a+b+x>=2(b+x)`. Thus lowering each `k_j` to 1 cannot increase the scalar expression. We obtain

    H>=Phi_1,
    Phi_1=a/[2(b+1)]+sum_i2a/(D_i+b+1)
               +H_{CC}+H_{CI}.                    (4)

This is a virtual degree-one envelope. For odd `a`, it need not be the harmonic index of a graph with a matching core. No graph with a nonintegral number of edges is constructed, and no matching mass is transferred to such an object. The comparison is the finite scalar derivative calculation (3).

## 3. The accepted degree-one envelope has no algebraic parity requirement

We explain explicitly why the earlier even-`a` restriction can be dropped for (4). The earlier graph theorem needed even `a` to realize its matching core. Its lower-envelope proof uses only the following algebra and `a>=b+1`, all of which hold here because `K>=1`.

First, using satellite degrees at most `b`, the outside-core part of (4) is bounded below by

    L(D)=2b-2sum_i(r_i+b+1)/(D_i+b+1)
                    +sum_{ij in E(C)}2/(D_i+D_j).

Every `D_j>=a>=b+1`, so

    partial L/partial D_i
       >=2(b+1)/(D_i+b+1)^2>0.

Lowering all `D_i` to `a+r_i` therefore gives the satellite-free degree-one expression. Completing a missing hub edge decreases that expression by the accepted endpoint-loss calculation. In that calculation, for an endpoint of hub degree `a+r`, set `x=a+r+1`; its old incident edges lose more than `1/(2x)` because

    (4a+r)x-(x+b)(x+b+1)
       =(3a-2b-2)x-b(b+1)>0

under `a>=b+1`. The two endpoint losses together exceed the new edge contribution `2/(x+y)`. This calculation is in real positive counts and does not use the parity of `a`.

The resulting completed scalar envelope is

    Phi_1>=h_0(a,b),
    h_0(a,b)=a/[2(b+1)]+2ab/(a+2b)
                    +b(b-1)/[2(a+b-1)].           (5)

Finally the earlier scalar proof gives, for every real `a>=b+1` and integer `b>=1`,

    h_0(a,b)>2sqrt(a+2b)-31/8.                     (6)

To display the parity-free check, put `u=b+1>=2`, `z=sqrt(a+2b)`, and `B=7u/4+2`. The lower bound used in that proof has its difference from `2z-31/8`, multiplied by `2uz^2`, equal to

    N(z)=z^2(z-2u)^2+Bz^2-u(7u^2-13u+6).

Here `z^2>=3u-2`. For `z>=u`, completion of the square gives

    N(z)>=(903/64)(u-2)^2+(555/16)(u-2)+63/16>0.

For `sqrt(3u-2)<=z<=u`, the derivative

    N'(z)=4z(z-2u)(z-u)+2Bz

is positive. At the left endpoint, the elementary bound `sqrt(3u-2)<=(3u+14)/8` yields `N/u>=(2u^2+5u-6)/4>0`. Thus (6) holds without any parity hypothesis. Every denominator is positive on the stated range.

Combine (1), (4), (5), and (6):

    H>2sqrt(a+2b)-31/8>=sqrt(8F)-31/8.

This proves the stated family theorem. It includes mixed disjoint edges and cycles whenever `a>=b+2`, and arbitrary mixtures of positive-degree regular components under `a>=b+K`. The sharp private-leaf sequence with a degree-one core remains in the class, so its limiting deficit `31/8` prevents improving the universal constant within this enlarged class.

## 4. Exact protected-support barriers outside the regular envelope

The audited compression theorem bounds unprotected vertex multiplicities. It does not regularize the induced graph on the protected support, or complete its incidence to hubs. Two elementary examples make these limitations precise.

**Deleting non-support core edges can increase the harmonic index at fixed `F`.** Take the four-vertex path `1-2-3-4`, with protected matching edges `12` and `34`. Its fractional matching mass is 2 and its harmonic index is

    H(P_4)=2/3+1/2+2/3=11/6.

Delete the middle edge `23`, which is outside the protected matching. The protected support and optimum `F=2` survive, but the result is `2K_2`, whose harmonic index is 2. Thus this deletion increases `H` by `1/6`. The cover with all four values `1/2` certifies the matching optimum. Protected support does not justify discarding unused internal edges for a lower-bound argument.

**Completing an unprotected vertex to the one-valued cover hubs can increase `H` at fixed `F`.** Let hubs be `u,v`, protected witnesses be `p,q`, and one additional vertex be `w`. Initially take edges

    up, vq, uv, uw.

The protected matching `up,vq` has mass 2, and the cover with values 1 on `u,v` and 0 on `p,q,w` has objective 2. Thus `F=2` and `w` is outside a protected optimum. The degrees are `d_u=3,d_v=2,d_p=d_q=d_w=1`, so

    H=1/2+2/3+2/5+1/2=31/15.

Complete the neighborhood of `w` by adding `vw`. The same matching and cover still certify `F=2`; now `d_u=d_v=3`, `d_w=2`, and

    H=1/2+1/2+1/3+2/5+2/5=32/15.

Completion raises `H` by `1/15`. A universal reduction cannot simply complete every outside vertex to all cover hubs and claim a harmonic lower envelope.

These are barriers to unconditional transformation rules. They do not show that a more carefully charged transformation is impossible, and neither example violates the finite `31/8` inequality.

## Validation and remaining boundary

Self-review checked the fractional-perfect core and upper cover certificate, optional equality/protected-support case, the distinction between graph transformations and virtual scalar envelopes, fixed hub degrees in the derivative comparison, all size conditions and denominators, the parity-free use of the accepted scalar algebra, and both exact fixed-`F` counterexamples.

This supplies a new substantive structured regime and identifies two precise reasons the audited compression theorem does not immediately imply a universal matching-core reduction. Irregular protected cores and nonuniform core-to-hub incidence remain unresolved. No astronomical enumeration is proposed or executed. Universal finite `31/8`, an extremal classification, and novelty remain open. Independent exact-artifact review is required before promotion. Only this research note is delivered; numerical/search usage remains **0 seconds**, queries **0**.
