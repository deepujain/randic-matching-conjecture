# Controlled finite cutoff iteration attains the endpoint Randić remainder

Written 2026-11-28. **Candidate uniform endpoint theorem, pending
independent exact-artifact review:**

    R >=[3/2^(1/3)]F^(2/3)-O(F^(8/15)),           (1)

with an absolute constant. This removes the fixed positive epsilon
from the previously derived finite-iteration exponents. It does not
take their limiting exponent inside an uncontrolled O_k constant.
Instead, for each sufficiently large F, a finite square-root cutoff
schedule has its entire loss recurrence bounded uniformly in both F
and the number of stages. The final endpoint cutoff is an explicit
absolute multiple of F^(1/3).

This remains above the known necessary correction scale F^(1/3).
No optimal error, zero-error finite coefficient, novelty, or full-graph
classification is claimed. Only this note was written. Numerical/search
usage is zero seconds, queries zero, seed none. No numerical process,
core edit, commit, publication, contact or delegate was used.

## Inputs and exact acceptance boundary

The retained-surplus ledger and finite weighted tail bound are in
`overnight-randic-remainder-frontier.md`, SHA-256
`e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`,
and `overnight-randic-adaptive-remainder.md`, SHA-256
`aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.
Their inequalities are restated below. The new assertion (1), including
uniform control for a stage count depending on F, is not promoted
without independent audit of this artifact and those inputs.

The qualitative cross-rectangle side-size source is not needed for
the proof. In particular no rate is inferred from its qualitative
o(1) conclusions, and this result does not depend on accepting a
full-graph structural interpretation of that rectangle.

All degrees below are original graph degrees. Every matching is a
restriction of the same original optimum; the graph itself is unchanged.

## 1. Restated finite paid certificate and tail bound

For a retained feasible matching of mass f>0 supported on vertices
with original degree at most 1<=D<B, let

    eta=sqrt(D/B),   delta=|{d>B}|/B<1,
    T=sum_e z_e sqrt(d_ud_v),
    Y=c+sum_v ell_v d_{d<=B}(v)<=3m,
    c=e({d>B},{d<=B}),   K_*=3/2^(1/3).

The retained-surplus certificate defines a nonnegative slack

    E=R+2(1-delta)sqrt(DB)
                     -K_*[(1-eta)(1-delta)]^(1/3)f^(2/3)>=0.
                                                               (2)

Retaining its Cauchy and AM-GM debts gives the finite tail bound

    retained mass on edges with max(d_u,d_v)>M
       <=12 E Y^2/[(1-eta)f^2M],
                       whenever M>=8T/f.          (3)

The derivation counts actual fractional matching weights, not vertices.
It includes no induced-index comparison and allows c=0. These are the
only candidate inputs needed from the preceding adaptive branch.

## 2. Normalize a natural-scale cutoff and bound the slack uniformly

As before it suffices to handle

    R<=K_*F^(2/3),                                (4)

because its complement already exceeds the leading target. Since
K_*<3, the elementary m<=2R^2 gives

    m<=18F^(4/3).

Write ell=F-f for mass already removed from the original optimum.
For any current cutoff D, choose

    D=F^(1/3)s,
    B=F^(4/5)D^(-1/5)=F^(11/15)s^(-1/5).         (5)

We will use only A<=s<=F^(2/15), where A is an explicit large
absolute constant fixed in Section 4. This implies D<=F^(7/15),
D<B and B>=F^(2/3). Direct bounds give

    eta<=F^(-3/25),
    delta<=36F^(-2/25),
    sqrt(DB)=F^(8/15)s^(2/5).                     (6)

For sufficiently large F these are at most one half where needed.

For numbers in [0,1], x^a>=x whenever 0<a<=1. The inequality
1-uvw<=(1-u)+(1-v)+(1-w) therefore gives

    1-[(1-eta)(1-delta)]^(1/3)(f/F)^(2/3)
       <=eta+delta+ell/F.

Using (4) in (2), K_*<3 and delta>=0,

    E<=3ell F^(-1/3)+3F^(2/3)(eta+delta)+2sqrt(DB).

The balanced choice of B in (5) has

    F^2/B^2=sqrt(DB),
    F^(2/3)eta<=[sqrt(DB)],
    F^(2/3)delta<=36sqrt(DB).

Thus the useful entirely finite upper bound is

    0<=E<=3ell F^(-1/3)+113F^(8/15)s^(2/5).       (7)

The bound depends on the actual original mass lost, rather than
resetting it to a fresh per-stage allowance.

## 3. A uniform recurrence for total original mass lost

Suppose the current f>=F/2 and eta<=1/2. Then T<=m and
Y<=3m imply

    T/f<=36F^(1/3),
    12Y^2/[(1-eta)f^2]<=279936F^(2/3).

In particular any next cutoff M=F^(1/3)s_next with s_next>=288
satisfies the finite tail condition in (3). Applying (3) and (7),
the new mass removed is at most

    839808 ell/s_next
       +31632768 F^(13/15)s^(2/5)/s_next.

Fix G=10^8, which exceeds both coefficients, and normalize the total
original loss by L=ell/F^(13/15). Every valid restriction step
therefore satisfies

    L_next<=(1+G/s_next)L+G s^(2/5)/s_next.        (8)

This recurrence includes all earlier removed mass, because
ell_next=ell+(newly removed retained mass). It does not assume that
mass removed before the current cutoff can be restored or ignored.

## 4. A finite square-root schedule with uniform sums

Set the absolute endpoint multiplier

    A=G^5,

and assume F>=A^15. Begin with an original optimal matching and
restrict it to

    D_0=F^(7/15)=F^(1/3)s_0,
    s_0=F^(2/15)>=A^2.

Original high-degree vertex counting gives

    ell_0<=2m/D_0<=36F^(13/15),  hence L_0<=36.   (9)

Repeatedly set s_(j+1)=sqrt(s_j) while s_j>A^2. Let J be the
first index with s_J<=A^2; it is finite. If there was any such
square-root step then A<s_J<=A^2. Append one final cutoff
s_final=A. Thus all thresholds decrease, remain at least A, and
all restrictions keep precisely the original matching edges below
their current original-degree cutoff. Equality s_0=A^2 simply means
there are no intermediate square-root steps before the final one.

For the intermediate square-root steps, reverse the finite sequence:
s_(j+1)=s_J^(2^(J-j-1)). Hence

    sum_intermediate 1/s_next <=1/(A-1),
    sum_intermediate s^(2/5)/s_next
       =sum_intermediate s_next^(-1/5)
       <=1/(A^(1/5)-1)=1/(G-1).

These follow from 2^r>=r+1 and geometric sums. The final step
contributes respectively 1/A and at most A^(-1/5)=1/G.
Consequently the full schedule, and every prefix, obey

    sum_steps 1/s_next <3/A,
    G sum_steps s^(2/5)/s_next <3.                (10)

Unrolling the finite recurrence (8), using

    product_steps(1+G/s_next)
       <=exp(G sum_steps1/s_next)
       <exp(3/G^4)<3,

gives for every prefix

    L<3(36+3)=117.                                (11)

Crucially, these constants do not depend on J, F, or the graph.
The schedule can have a growing finite number of stages because
its forcing sum and multiplicative amplification were bounded
explicitly, rather than hidden in an O_J constant.

## 5. Verify all hypotheses throughout the schedule

The argument above uses f>=F/2 before each application of the tail
bound. This is a valid bootstrap, not a circular assumption. Initially
(9) ensures it. Given it at one step, (8) applies and the uniform
prefix estimate proves ell_next<117F^(13/15). Since
F^(2/15)>=A^2>234, this implies f_next>F/2. Induction establishes
the condition for the full finite schedule.

For every current D<=D_0, (6) gives
eta<=F^(-3/25)<=G^(-9)<1/2 and
delta<=36F^(-2/25)<=36G^(-6)<1/2, since F>=A^15=G^75.
Every next cutoff has s_next>=A>288, so M>=8T/f as required.
All original-degree and positive-factor conditions in (2)-(3)
therefore hold on every step, including the last.

This also proves that no exceptional graph or matching choice can
force early termination by invalidating a positivity condition.

## 6. Final endpoint certificate

At the final cutoff,

    D=A F^(1/3),    B=A^(-1/5)F^(11/15),
    ell<117F^(13/15),
    eta=A^(3/5)F^(-1/5),
    delta<=36A^(2/5)F^(-2/15),
    sqrt(DB)=A^(2/5)F^(8/15).

The finite paid certificate (2), or the same estimate used to derive
(7), now proves the explicit weaker inequality

    R>=K_*F^(2/3)
                   -[351+113A^(2/5)]F^(8/15),    (12)

for every graph in (4) with F>=A^15. The 351 is 3 times the
uniform original-mass-loss bound 117. The complement of (4)
already satisfies a stronger lower bound. Thus (12) is universal
on that explicit, extremely coarse range and proves (1) with an
absolute constant. Enlarging the constant covers bounded F if an
all-F error formulation is wanted; F=0 is immediate.

The constants were deliberately chosen for transparent finite
control, not practicality or an optimized threshold. In particular
A=10^40 and A^15=10^600 are sufficient symbolic bounds, not
results of a numerical parameter search.

## Boundary and validation

This endpoint proof differs from taking k to infinity in the earlier
fixed-stage theorem. The initial counting loss already has the target
F^(13/15) scale; carefully spaced finite cutoffs keep the cumulative
tail cost uniformly bounded, and the final constant-multiple natural
degree cutoff is explicitly permitted by M>=8T/f. Both the growing
stage count and the matching mass lost before every stage have been
accounted for.

The calculation does not lower the exponent below 8/15. Reaching the
known-family F^(1/3) scale needs additional information beyond the
same balanced hub and square-root-volume costs. Qualitative rectangle
side sizes alone provide no uniform error rate, and no such rate is
assumed here. No classification, edited-index comparison or historical
novelty is claimed.

Self-review checked the finite slack bound, all recurrence coefficients,
the reverse-square-root sum estimates, the uniform prefix bootstrap,
the final natural-scale cutoff condition, and the explicit uniform
constant in (12). Independent exact-source review is required before
promoting this candidate endpoint theorem. Only this note was
delivered; no numerical process, query, core edit or publication occurred.
