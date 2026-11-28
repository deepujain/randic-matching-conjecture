# Finite iteration of the adaptive Randić matching-tail certificate

Written 2026-11-28. Bounded symbolic exploration. **The following results
are conditional pending independent audit of their candidate dependencies
and this exact artifact.** For each fixed nonnegative integer k, put

    a_k=(2/5)^k,
    r_k=(40-4a_k)/(75-12a_k).

Then the adaptive paid-credit scheme proves

    R >=[3/2^(1/3)]F^(2/3)-O_k(F^(r_k)).           (1)

The first four exponents are

    r_0=4/7,  r_1=64/117,  r_2=328/609,
    r_3=552/1031.

They decrease to 8/15. In particular the finite-stage theorem implies,
for every fixed epsilon>0,

    R >=[3/2^(1/3)]F^(2/3)
                          -O_epsilon(F^(8/15+epsilon)).    (2)

This does **not** establish O(F^(8/15)) by taking infinitely many
stages: the constants and sufficient F thresholds depend on k. It
does not establish the natural O(F^(1/3)) remainder or its optimality,
and no literature novelty is claimed.

Only this note was written. Numerical/search usage is zero seconds,
queries zero, seed none. No numerical process, core edit, publication,
commit, contact or delegate was used. The plan is to prove an explicit
finite transfer step, preserve a single budget for all mass lost from
the original optimum, solve its exponent recurrence, and delimit the
fixed point without making an unjustified infinite-stage inference.

## Candidate dependencies and exact finite inputs

The retained-surplus ledger is in
`overnight-randic-remainder-frontier.md`, SHA-256
`e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
The debt and tail derivation is in
`overnight-randic-adaptive-remainder.md`, SHA-256
`aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.
These were candidate sources awaiting independent acceptance when
this branch was assigned. The statements here must not be promoted
solely on this self-review.

Their needed finite facts, in original degrees, are as follows. For
matching mass f>0 supported on degrees at most 1<=D<B, define

    c=e({d>B},{d<=B}),  delta=|{d>B}|/B<1,
    eta=sqrt(D/B)<1,  A=1-eta,  kappa=sqrt(1-delta),
    T=sum_e z_e sqrt(d_ud_v),
    U=sum_e z_e/sqrt(d_ud_v),
    S=sum_v ell_v d_{d<=B}(v),
    Y=c+S<=3m.

Here S sums only loaded vertices; the degree inside {d<=B} is used
there. Set K_*=3/2^(1/3) and

    E_slack=R+2(1-delta)sqrt(DB)
                      -K_*[(1-eta)(1-delta)]^(1/3)f^(2/3).

The finite certificate and debt-tail inputs are

    E_slack>=0,                                   (3)

    retained mass with an endpoint degree>M
       <=12 E_slack Y^2/[(1-eta)f^2M]
                       whenever M>=8T/f.          (4)

They follow by retaining the positive unused internal-edge surplus,
the used Cauchy debt U-f^2/T and the degree AM-GM debt. They are
weighted matching-mass statements, not bounds on edge or vertex
counts. No asymptotic endpoint concentration is substituted for (4).

The original edge estimates give m=O(F^(4/3)) whenever
R<=3F^(2/3). Consequently, if f~F, we have

    Y^2/f^2=O(F^(2/3)),   T/f=O(F^(1/3)).         (5)

## 1. A finite exponent transfer step

As in the two-stage proof, it suffices to handle graphs with

    R<=K_*F^(2/3).                                (6)

The complementary graphs already exceed the leading target. Fix a
desired error exponent r with 8/15<r<=4/7 and suppose a retained
restriction of the original optimum has

    F-f=O(F^(r+1/3)),  support degrees<=D=F^d,
    1/3<d<2/3.

Choose B=F^b, b=(4-d)/5. Then D<B and b>2/3.
Counting original hub degrees and using m=O(F^(4/3)), the separate
finite error terms have exponents

    matching-mass cost:             r,
    hub-relative cost:             2-2b=(2+2d)/5,
    additive sqrt(DB) cost:         (d+b)/2=(2+2d)/5,
    relative-used-credit cost:      2/3+(d-b)/2
                                             =4/15+3d/5.

The last is at most (2+2d)/5 because d<=2/3. Write

    s(d)=(2+2d)/5.

All factors in the finite certificate tend to positive constants,
and f~F because r+1/3<1. Under (6), bounding its positive powers
on compact intervals yields

    E_slack=O(F^max(r,s(d))).                     (7)

For an intermediate stage with s(d)>=r, set

    d_next=s(d)+1/3-r,
    M=F^(d_next).

If 1/3<d_next<d, condition M>=8T/f follows eventually from
(5). Applying (4), the matching mass additionally removed in
restricting to this threshold is

    O(F^(s(d)+2/3-d_next))=O(F^(r+1/3)).          (8)

This is the finite transfer step. The original mass already lost is
not reset: the new total loss is the old loss plus (8). For a fixed
number of stages their constants add, so the total remains
O_k(F^(r+1/3)). No deleted matching mass is restored or ignored.
All restrictions are by *original* endpoint degrees on the same
optimal matching. Repartitioning hubs does not change the graph.

At a final stage with s(d)<=r, the finite certificate immediately
gives the desired O(F^r) remainder, using the accumulated mass budget.

## 2. Choosing a finite schedule and solving its recurrence

To initialize the desired shared loss budget by elementary counting,
choose

    d_0=1-r.

The original optimum restricted to D_0=F^(d_0) then loses at most
2m/D_0=O(F^(r+1/3)). At subsequent stages the transfer rule is

    d_(j+1)=11/15-r+(2/5)d_j.                     (9)

We choose r so that after exactly k adaptive filters the final
threshold satisfies s(d_k)=r, equivalently

    d_k=(5r-2)/2.                                 (10)

The affine recurrence has the exact solution

    d_j=d_*+(2/5)^j(d_0-d_*),
    d_*=11/9-5r/3,
    d_0-d_*=2(3r-1)/9.

Substituting (10) with a=(2/5)^k gives

    75r-40=4a(3r-1),
    r=(40-4a)/(75-12a)=r_k.                       (11)

For every finite k, 8/15<r_k<=4/7. Also d_0<2/3,
d_k=(5r_k-2)/2>1/3, and the sequence d_j strictly decreases
when k>0. To see the latter, d_0>d_* and the recurrence contracts
its positive difference from d_* by 2/5. Thus every threshold in
this finite schedule lies in (1/3,2/3); each next threshold is
smaller than the previous one and eventually exceeds 8T_j/f_j
by its positive exponent gap above 1/3.

For j<k, d_j>d_k implies s(d_j)>r_k, so (7)-(8) apply
with the stated intermediate exponent. At j=k the scalar certificate
gives O(F^(r_k)). This proves (1) by finite induction. Its constants
and sufficiently-large-F threshold may depend on k, but never on
the graph or the choice of its original optimum.

## 3. A concrete additional improvement: two adaptive filters

For k=2, the schedule can be written entirely with denominator 609:

    r=328/609,
    (d_0,d_1,d_2)=(281,231,211)/609,
    (b_0,b_1,b_2)=(431,441,445)/609.

The corresponding slack exponents are

    (s_0,s_1,s_2)=(356,336,328)/609.

The shared total lost-mass exponent is
r+1/3=531/609. The first restriction's counting loss is
(812-281)/609=531/609. The additional losses from the two
tail estimates have exponents

    (356+406-231)/609=531/609,
    (336+406-211)/609=531/609.

Here 406/609=2/3 in the tail factor, and the smallest endpoint
threshold exponent 211/609 exceeds 1/3=203/609. Thus this
schedule really uses only finite valid tail steps, and yields the
concrete conditional improvement O(F^(328/609)). It improves on
64/117 because 328*117<64*609.

For k=1, (11) reproduces r=64/117 and the previous two-stage
thresholds exactly. For k=0 it reproduces d_0=3/7, b_0=5/7
and the original O(F^(4/7)) certificate. These checks establish
consistency of the recurrence with the earlier finite branches.

## 4. The limiting exponent is a finite-stage corollary, not an infinite proof

Equation (11) gives the exact difference

    r_k-8/15=4(2/5)^k/[5(25-4(2/5)^k)]>0.

It tends to zero. For example, choosing a finite k with
4(2/5)^k/105<=epsilon ensures r_k<=8/15+epsilon.
Applying the fixed-k theorem proves (2), with constants depending on
epsilon through that finite choice. This is a rigorous quantifier
order: first fix epsilon and k, then let F grow.

It is not legitimate to replace r_k by its limit inside O_k or
allow k to depend on F without controlling all constants and
thresholds. In particular the proof does not establish O(F^(8/15)),
a logarithmic correction at that exponent, or an infinite-stage
matching restriction.

The fixed point also describes a limitation of this particular scheme.
For a final support threshold F^d the separately estimated hub and
volume errors have exponents 2-2b and (d+b)/2. Minimizing their
maximum over b gives (2+2d)/5. The present tail step is justified
uniformly using only T/f=O(F^(1/3)) and an exponent d>1/3.
Consequently its terminal geometric cost is above 8/15, approaching
that value only as d decreases to 1/3. Getting a smaller exponent
requires additional information beyond these same costs and this
tail condition. This is not a graph-theoretic lower bound or a proof
that refined constants, a different ledger or another argument cannot
do better.

## Validation and boundary

The finite transfer step, full original-optimum mass budget, recurrence
solution, threshold order, all exponent identities and fixed-epsilon
quantifiers were self-checked symbolically. No polynomial rate is
imported from the qualitative sharp-sequence concentration theorem.
All assertions remain conditional on independent exact-source audits
of the stated candidate dependencies and this note.

The known family still shows a correction of order F^(1/3) is
necessary, while this scheme only supplies exponents above 8/15.
No natural-scale remainder, optimal exponent, finite zero-error
coefficient, classification or novelty is claimed. Only this note was
delivered; no numerical process, query, core edit or publication occurred.
