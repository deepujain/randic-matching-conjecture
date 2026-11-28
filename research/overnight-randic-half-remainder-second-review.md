# Second independent audit: finite schedule for the one-half Randić remainder

Written 2026-11-28. **PASS at the exact source hash below.** The
finite schedule, cumulative original matching losses, every-prefix
bootstrap, final actual-deficit estimate, and all-mass extension
are valid using the accepted finite joint-incidence dependency.
No blocking quantifier or circularity gap was found.

Reviewed source:

    research/overnight-randic-half-remainder.md
    SHA-256 17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f

The accepted mathematical conclusion at this hash is that an absolute
constant C exists such that every finite simple graph satisfies

    R>=K_*F^(2/3)-C F^(1/2),  K_*=3/2^(1/3).

The source gives an explicit, extremely coarse C. This review does
not establish optimality of exponent one-half, a universal one-third
correction, historical priority, or external human peer review.

Only this assigned review was written. Symbolic reconstruction only;
queries zero, numerical/search experiment time zero, seeds none.
No numerics, delegates, source/core edits, publication or commit.
The first review was not used as a mathematical input. The 25-minute
limit is a bound, not a claimed duration.

## 1. Exact dependencies and the tail interface

Input hashes checked directly:

- Joint incidence, `overnight-randic-joint-incidence.md`:
  `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.
- Finite matching tail, `overnight-randic-adaptive-remainder.md`:
  `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.
- Accepted endpoint restatement, `overnight-randic-endpoint-remainder.md`:
  `93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.

The same E_0 occurs in the joint and adaptive inputs, with
A_0=1-eta, kappa^2=1-delta, and L_0=sqrt(DB). The joint inequality
retains at least the adaptive Cauchy and AM-GM debts. Explicitly,

    E_0>=A_0 g+2A_0 f^2J/Y^2.

The weighted endpoint identities used by the tail lemma are
sum_e z_e(sqrt(d_u)-sqrt(d_v))^2=J and
sum_e z_e(a_e-T/f)^2/a_e=T^2g/f^2, where a_e=sqrt(d_ud_v).
At threshold M>=8T/f the pointwise tail split supplies the
factor 16/M. Since T<=Y/2, these facts give

    tail_mass<=12E_0Y^2/(A_0f^2M).

Thus the source correctly passes its strengthened slack into the
existing tail estimate. No new matching or degree convention is
silently introduced at this interface.

## 2. Constants and one-step original-loss recurrence

Restrict to R<=K_*F^(2/3). The complement already exceeds the
leading expression. With K_*<3, m<=2R^2 gives m<=18F^(4/3).
All restrictions use one fixed original optimum and original endpoint
degrees; ell always denotes all mass lost from that optimum.

The fixed constants are

    M_0=10^8, C_inc=11712, G_0=10^12,
    A=G_0^4=10^48, F_0=A^12=10^576.

For F>=F_0, the joint lemma's F>=M_0^30 condition holds. At a
current cutoff D=F^(1/3)s with 1<=s<=F^(1/6), and assuming
ell<=F/M_0^2, that lemma supplies f>=F/2, eta,delta<1/2 and

    E_0<=6ell F^(-1/3)+10sqrt(M_0)F^(1/2)sqrt(s),
    h<=2D+(2C_inc/M_0)E_0.

The general matching moment bound T<=m and Y<=3m give

    T/f<=36F^(1/3),
    12Y^2/(A_0f^2)<=279936F^(2/3).

The second coefficient is exactly 12*54^2*8. For the next cutoff
M=F^(1/3)s_next, s_next>=288 ensures M>=8T/f. Substituting
the joint slack bound into the tail estimate yields newly removed
mass at most

    1679616 ell/s_next
       +2799360sqrt(M_0)F^(5/6)sqrt(s)/s_next.

The numerical constants here are exact integer arithmetic, not an
experiment: 1679616=6*279936 and
2799360sqrt(M_0)=27993600000<G_0. Both coefficients can be
enlarged to G_0. For L=ell/F^(5/6), adding rather than replacing
the earlier loss gives

    L_next<=(1+G_0/s_next)L+G_0sqrt(s)/s_next.       (A)

Nested decreasing original cutoffs ensure that this tail is exactly
the additional removal required. No original matching mass is
restored or omitted from the recurrence.

## 3. Initialization and finite schedule

At D_0=F^(1/2), original degree counting loses at most
2m/D_0<=36F^(5/6). Hence the initial normalized loss is at most
36 and s_0=F^(1/6)>=A^2.

While s>A^(3/2), replace s by s^(2/3). The logarithm is reduced
by the factor 2/3, so a finite number of steps reaches a terminal
intermediate value s_J<=A^(3/2). Every actual crossing step has
previous value above A^(3/2), hence s_J>A. Append a final step
to A. Thus every cutoff decreases, all multipliers remain within
[A,s_0], and every next multiplier exceeds 288. The hypothetical
empty intermediate sequence is also harmless, although the stated
s_0>=A^2 already forces at least one intermediate step.

The final cutoff D=A F^(1/3) remains below D_0, since
F^(1/6)>=A^2>A. In particular every current cutoff satisfies the
joint lemma's permitted range before that lemma is invoked.

## 4. Reverse sums and uniform unrolling

For each intermediate step, sqrt(s)/s_next=s_next^(-1/4).
Reversing its finite endpoint sequence gives values
s_J^((3/2)^r), r=0,...,J-1. Since s_J>A and
(3/2)^r>=1+r/2, the nonnegative sums are bounded by

    sum_intermediate 1/s_next<=1/(A-sqrt(A)),
    sum_intermediate sqrt(s)/s_next
       <=1/(A^(1/4)-A^(1/8))
        =1/(G_0-sqrt(G_0)).

The final step contributes 1/A to the first sum and at most
sqrt(A^(3/2))/A=1/G_0 to the second. As sqrt(A)>2 and
sqrt(G_0)>2, the full finite schedule, and hence every prefix, obeys

    sum 1/s_next<3/A,
    G_0 sum sqrt(s)/s_next<3.

All finite products from (A) are therefore bounded by

    exp(G_0 sum 1/s_next)<exp(3/G_0^3)<3.

Unrolling a valid finite prefix with initial loss at most 36 gives

    L<=product_factors*(36+sum_forcing)<3(36+3)=117.

This estimate is uniform in the number of stages. The infinite
geometric series only dominate finite sums; neither an infinite
restriction process nor a limit inside stage-dependent constants
is being taken.

## 5. Every-prefix bootstrap is noncircular

The hypothesis ell<=F/M_0^2 is stronger than f>=F/2 and must be
established separately. Here

    F^(1/6)>=A^2=G_0^8>117M_0^2.

It first validates the initial ell<=36F^(5/6). Suppose it holds
before a particular restriction. All current joint hypotheses now
hold, so the corresponding recurrence step is valid. The bound on
that valid prefix then gives

    ell_next<117F^(5/6)<F/M_0^2.

This is a finite induction, not an assumption about the unknown
final matching. It validates f>=F/2, the slack estimate, positivity
of A_0,kappa, the permitted current s range, and the next tail
threshold at every invocation. The potential concern that the
uniform prefix estimate presupposes all future steps is avoided:
each prefix's sums and products are bounded by the predetermined
finite schedule, independently of whether later steps have yet
been proved admissible.

## 6. Actual deficit: the negative slack is essential and retained

Let Def=K_*F^(2/3)-R>=0 in the bounded-ratio class. Rearranging
the exact E_0 definition gives the identity

    Def=K_*[F^(2/3)-A_0^(1/3)kappa^(2/3)f^(2/3)]
                                  +2kappa^2L_0-E_0.

For factors in [0,1], the relative leading-factor loss is at most
eta+delta+ell/F. Since K_*<3 and kappa^2<=1, this proves
source (18), including its final -E_0 term. An upper bound on
E_0 alone would indeed have been insufficient.

The joint hub count supplies

    3F^(2/3)delta=3h/M_0
       <=6D/M_0+(6C_inc/M_0^2)E_0.

As 6C_inc/M_0^2<1, the net coefficient of E_0 is negative.
Since E_0>=0, dropping it weakens the upper bound on Def in the
correct direction. The result is

    Def<=3ell F^(-1/3)+3F^(2/3)eta+2L_0+6D/M_0.

At D=F^(1/3)s, the last three terms are at most

    [3/sqrt(M_0)+2sqrt(M_0)+6/M_0]
                               F^(1/2)sqrt(s)
       <=5sqrt(M_0)F^(1/2)sqrt(s).

For the D term one needs F^(-1/6)sqrt(s)<=1; it follows from
s<=F^(1/6) and F>=1. The coefficient comparison holds already
for M_0>=4. At final s=A and ell<117F^(5/6), this proves

    Def<=[351+5sqrt(M_0 A)]F^(1/2), F>=F_0.

The complementary R>K_*F^(2/3) class satisfies the same lower
bound immediately. The deduction controls the actual deficit,
not merely the paid slack.

## 7. All masses and verdict

For 0<F<F_0=A^12,

    K_*F^(2/3)/F^(1/2)=K_*F^(1/6)<3A^2.

Thus R>=0 suffices on this bounded interval after adding 3A^2
to the large-F constant. At F=0 the graph has no edges and R=0.
Consequently the explicit absolute choice

    C=351+5sqrt(M_0 A)+3A^2

does establish the all-graph theorem as stated. Isolated vertices
do not affect any degree count, matching mass, or edge index.

**PASS**, no blocking revisions requested, at exact source hash
`17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.
The new universal one-half remainder follows from the accepted
joint-incidence input and the verified finite schedule. The constants
are symbolic and extremely coarse, and this review makes no claim
of practical parameter quality or historical novelty. The known
necessary one-third scale remains a separate lower obstruction;
no optimal remainder, universal one-third theorem, zero-error finite
coefficient, or full extremal classification is accepted here.
