# A protected false-twin module can resist every induced harmonic compression

Written 2026-11-28. Bounded symbolic exploration; new deductions are
candidate results pending independent exact-artifact review. This note
gives a structured obstruction to a finite-harmonic reduction route.
It does not improve the eventual finite threshold or prove or disprove
the universal inequality H>=sqrt(8F)-31/8.

The obstruction is stronger than arbitrary deletion failing. All
unprotected vertices have identical neighborhoods, have degree five,
and are adjacent only to five exposed cover hubs. Every proper induced
reduction preserving F increases H. Changing the protected optimal
matching does not remove this obstruction. The family is far from the
putative sharp harmonic regime; it rules out an unconditional module
compression, not a compression with a proved low-deficit hypothesis.

## Scope, inputs, and plan

Only this assigned note was written. Queries zero; numerical/search
time zero; seeds none. No numerical process, script, delegate, core
edit, publication or commit was used. The 25-minute assignment limit
is a bound, not a claimed duration.

The current shared Warp Speed source and relevant evidence/quality
references were read. No graph-research project adapter was found;
none was reconstructed. Mathematical inputs read directly and hashed:

- `overnight-harmonic-stopping-schedule.md`, SHA-256
  `f5e8ead43989956d4cd0c16b0b222e556933b27eb4a30221c679ce97cec168c4`;
- candidate `overnight-harmonic-cover-frontier.md`, SHA-256
  `390cdc8bcaabba64ada4cc65b9249fdfc6a53e0286174b872c0127b6d4f48c26`;
- `overnight-harmonic-bounded-mass.md`, SHA-256
  `71582bf893b1d6c5909f8ecb0c8855531bd6fb8954b825af0241bc7b5281d944`.

The current finite proof handles F>=7,777,636. The protected-support
compression already gives a finite but enormous reduction below a
fixed mass bound. The candidate cover obstruction was motivation,
not an assumed lemma. All facts needed for the new family are proved
below. In particular this note does not reuse its nonregular-core
envelope as an unproved input.

Plan and stopping rule: preserve a half-integral optimal support;
test structured neighborhood/twin compression outside that support;
derive an exact operator obstruction if it exists; stop rather than
extrapolate to the universal finite conjecture. The controlling
principles were to preserve original degrees until explicitly
recomputed, distinguish an operator failure from a conjecture
counterexample, and leave exact reproducible algebra for review.

## 1. A five-hub graph with a completely uniform outside module

For integers r>=1 and t>=0, define G_(r,t) as follows:

- Five hubs h_1,...,h_5 are independent.
- For each i and j=1,...,r add an arm h_i-x_(i,j)-y_(i,j),
  with no other edges at x_(i,j),y_(i,j).
- Add t false twins u_1,...,u_t, each adjacent to all five hubs
  and to no other vertex. They are independent.

The degrees in this graph, before any deletion, are exactly

    d(h_i)=r+t,  d(x_(i,j))=2,
    d(y_(i,j))=1,  d(u_a)=5.

This is a finite simple bipartite graph. For t>=5, protect all 5r
arm edges x_(i,j)y_(i,j), together with five hub-twin edges forming
a matching of the five hubs to five distinct twins. This is an
integral, hence half-integral, matching of mass

    F=5r+5,   q=2F=10r+10.                       (1)

The cover taking value one on all hubs, one-half on every arm
vertex, and zero on all twins has objective 5+5r. Thus the protected
matching is optimal by the elementary matching-cover inequality.
Its support W has exactly q vertices. The remaining t-5 vertices
are independent degree-five false twins whose neighbors are only
the five one-valued cover hubs. For the parameter choices below,
the hubs have much larger degree than five, so the outside vertices
are non-hubs in the ordinary degree sense as well.

In fact the exact mass formula for all t is

    F(G_(r,t))=5r+min(5,t).                       (2)

For t<5, match t hubs to the twins and retain all arm pairs. The
cover with value one on every x_(i,j) and on every twin, and zero
elsewhere, has objective 5r+t, proving optimality. For t>=5 use
the matching and cover above. No numerical LP is needed.

## 2. The harmonic index is explicit and decreases with twin count

Counting the three edge types using their actual degrees gives

    H_r(t)=10r/3+10r/(r+t+2)+10t/(r+t+5).         (3)

Here the first term is from arm-pair edges; the second is from
hub-arm edges; the third is from hub-twin edges. Equation (3) is
also a rational function of real t>=0, which permits an exact
monotonicity check on an interval without a numerical search.

Differentiate:

    H_r'(t)/10
       =(r+5)/(r+t+5)^2-r/(r+t+2)^2.

The numerator after multiplication by its positive denominator is

    N_r(t)=-r^2+(4t-1)r+5(t+2)^2.                 (4)

Fix an integer K>=6 and choose

    r>=8(K+3).                                   (5)

For every real t in [0,K],

    r(4t-1)<=4r(K+3)<=r^2/2,
    5(t+2)^2<5(K+3)^2<=5r^2/64.

Consequently N_r(t)<-27r^2/64<0, and

    H_r(j)>H_r(K) for every integer 0<=j<K.       (6)

This is exact rational monotonicity. It accounts for all degree
changes in the graph, including harmonic increases on surviving
hub-arm edges; those increases outweigh the removed module edges.

## 3. Every induced reduction preserving F is covered by that calculation

Deleting any hub lowers F by at least one: the remaining hubs and
all x vertices form an integral cover of size 5r+4. Deleting an
x vertex also lowers F by at least one: all hubs and the remaining
x vertices form a cover of size 5r+4. If y_(i,j) is deleted, use
the cover consisting of all hubs and all x vertices except x_(i,j).
Its size is again 5r+4, since the only surviving edge at that
omitted x vertex is covered by its hub.

Further vertex deletion cannot increase fractional matching mass.
It follows that any induced subgraph of G_(r,K) with the same
F=5r+5 must retain all hubs and all arm vertices. It can only
delete twins. By (2), it must retain at least five of them.
Combining this fact with (6) proves:

> Under (5), every proper induced subgraph of G_(r,K) with the
> same maximum fractional matching mass has strictly larger
> harmonic index.

In particular there is no harmonic-nonincreasing induced deletion
of one unprotected twin, of a larger outside subset, or of the
whole unprotected module. Identifying two false twins and keeping
their common neighborhood has precisely the graph effect of
deleting one twin, so that structured merge also increases H
whenever it preserves F.

This does not depend on protecting an unfortunate optimum. Every
optimal fractional matching must give weight one to every arm-pair
edge. One way to see it is to pair it with the half-cover used in
Section 1. Complementarity forces each y vertex, whose cover is
one-half, to be saturated. Its sole incident edge therefore has
weight one; the corresponding x vertex has no remaining capacity
for a hub edge. Each hub must then be saturated by twins. In an
extreme optimum the remaining bipartite hub-twin matching can be
taken integral, protecting five distinct twins. All such choices
are symmetric, and the induced-subgraph statement above in any
case applies independently of which optimum was selected.

For K>=6 the exposed cover hubs cannot be hidden by changing the
optimal cover either. For each twin there is an optimal matching
omitting it. Complementarity with that matching forces its value
to zero in every optimal cover. Every hub must consequently have
cover value at least one, and optimality gives value exactly one.
This family therefore avoids the earlier candidate obstruction's
hidden half-valued hubs: failure persists even when all five hubs
are fully exposed and the outside neighborhoods are identical.

## 4. A compact exact witness and the size implication

A smaller parameter choice than (5) suffices for a concrete case.
Take K=6 and r=33. The polynomial (4) increases with t>=0, and

    N_33(6)=-1089+759+320=-10<0.

Thus H_33 decreases on [0,6]. Here F=170, q=340 and the graph
has 341 vertices. The only proper induced same-F reductions delete
one twin, and their exact harmonic increase is

    H_33(5)-H_33(6)
       =33/164-95/473
       =29/77572>0.                              (7)

There is also an unbounded consequence for stronger support-size
compression proposals. Set r=8(K+3) and let K tend to infinity.
Then

    q=80K+250,   |V|=81K+245,
    |V|-q=K-5~q/80.

Every one of these graphs resists every proper induced same-F
harmonic-nonincreasing reduction. Therefore no unconditional
theorem of that induced form can always reduce to q+o(q) vertices,
even when the unprotected set is one degree-five false-twin class
and the five cover hubs are already identified. This does not
rule out a polynomial bound with a larger linear constant, nor
non-induced transformations with separately proved harmonic payment.

## 5. Why this is a stopping boundary, not a finite-conjecture obstruction

These examples are far from sharp for the 31/8 inequality. Along
the unbounded family, H>=10r/3 is linear in r while sqrt(8F) is
of order sqrt(r). Thus their harmonic margin grows, rather than
approaching the proposed extremal deficit. They are not candidate
counterexamples to H>=sqrt(8F)-31/8.

The existing bounded-mass averaging lemma is also unaffected. It
requires a candidate set with hub degrees large relative to their
noncandidate neighbors. Here each hub has r protected arm neighbors
and only K twins, with r>=8(K+3); its relevant degree ratio is
close to one. Its sufficient deletion hypotheses are absent. The
current finite but enormous compression bound is not contradicted.

The precise new failure is an unconditional attempt to replace a
false-twin module by fewer vertices while protecting matching mass,
even after optimally selecting the protected support. A viable
stronger reduction would have to use an additional low-deficit
hypothesis to exclude these protected arms, alter the protected
core by a separately paid transformation, or retain a large enough
module. No such additional inequality was proved in this task.
The branch stops at this explicit obstruction; no universal
extrapolation or novelty claim is made.

Validation: all three degree-based edge contributions in (3), the
derivative numerator (4), the interval bound (5), the matching and
cover in (2), each one-vertex cover obstruction, the exact fraction
in (7), the changing-support issue, and the linear size ratio were
self-checked symbolically. Independent exact-artifact review is
required before promoting these new deductions. Parent integration
and public delivery remain separate.
