# Positive unused credit and the current Randić remainder frontier

Written 2026-11-28. Bounded symbolic exploration. This note proves a
new finite paid-credit certificate, pending independent artifact review:

    R+2(1-delta)sqrt(DB)
      >=[3/2^(1/3)] [(1-eta)(1-delta)]^(1/3) f^(2/3),     (1)

where retained feasible matching mass f>0 is supported on original
degrees at most 1<=D<B, eta=sqrt(D/B), and
delta=|{d>B}|/B<1. Unlike the accepted finite certificate with xi,
this does not require a positive lower bound on the cross-edge count
or a separate tau/c estimate. Cross-edge count zero is allowed.

It does **not** improve the currently proved O(F^(4/7)) universal
remainder exponent. It retains a positive unused-edge surplus rather
than dropping it, and identifies why the present worst-case threshold
estimates still stop at that exponent. The natural F^(1/3) scale remains
unproved uniformly. No necessity of a 4/7 error is claimed.

Only this note was written. No numerical process, query, diagnostic,
core edit, publication, commit, contact or delegate was used. Numerical
usage is zero seconds, queries zero, seed none. Inputs read directly:

- `overnight-randic-hub-credit.md`, SHA-256
  `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.
- `overnight-randic-sharp-stability.md`, SHA-256
  `64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`.

Their paid ledger and relative matching-credit identity are the inputs.
The new surplus retention and closed finite inequality are established
below; the asymptotic endpoint concentration is not silently upgraded
to a uniform quantitative estimate.

## 1. Retain a positive part of the unused internal-edge ledger

Let H={d>B}, N=V minus H, c=e(H,N), and let a feasible matching
z of mass f>0 have endpoints only in L={d<=D}. For v in N put

    c_v=d_H(v), q_v=d_N(v), d_v=c_v+q_v,
    ell_v=sum_(e incident v)z_e.

Write U for its used original Randić contribution, V for the unused
N-internal contribution, Gamma for the total cross rise on replacing
the N denominator sqrt(d_v) by sqrt(c_v), and epsilon for the
matching endpoint exception. All degrees here are original.

At c_v>0, the accepted exact reciprocal manipulation gives the finer
bound before discarding its last factor:

    Gamma_v<=q_v sqrt(c_v)/
       [sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))].

The unused endpoint ledger gives
V>=(1/2)sum_(v in N)(q_v-ell_v)/sqrt(Bd_v).
Subtracting the finer Gamma estimate therefore yields

    V-Gamma>=Z-epsilon,
    Z=sum_(v in N,d_v>0)
       q_v^2/[2sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))^2],
    epsilon=(1/2)sum_(v in N,d_v>0)ell_v/sqrt(Bd_v).       (2)

Indeed the remaining q_v coefficient is

    q_v/(2sqrt(Bd_v))
       *[1-2sqrt(c_v)/(sqrt(d_v)+sqrt(c_v))]
     =q_v^2/[2sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))^2].

When c_v=0, Gamma_v=0 and this identity still gives exactly
q_v/(2sqrt(Bd_v)), since d_v=q_v. Isolates are omitted.
There is no missing no-cross-neighbor exception. Since c_v<=d_v,

    Z >=[1/(8sqrt(B))]sum_(v in N,d_v>0)q_v^2/d_v^(3/2).
                                                               (3)

The accepted relative credit bound epsilon<=eta U and paid hub
comparison X_tilde>=sqrt(1-delta)sqrt(c) now give

    R >=(1-eta)U+sqrt(1-delta)sqrt(c)+Z.             (4)

No used matching coefficient has also been offered as unused payment.
The nonnegative original H-H index is simply dropped.

## 2. Weighted volume converts this surplus into a closed certificate

Define the loaded internal degree volume and full loaded volume

    S=sum_(v in L)ell_v q_v,
    W=sum_(v in L)ell_v d_v,
    T=sum_e z_e sqrt(d_ud_v).

Here W>0. Matching feasibility and support imply

    2T<=W<=c+S.                                    (5)

The second inequality uses ell_v<=1 to bound the loaded cross
incidences by the number c of all cross edges. It introduces no
index transfer or loss of matching mass.

Cauchy and 0<=ell_v<=1 give

    S^2 <=[sum_(v in L)q_v^2/d_v^(3/2)]
                    [sum_(v in L)ell_v^2 d_v^(3/2)]
        <=8sqrt(B) Z sqrt(D) W.

All loaded vertices have d_v>0 and d_v<=D, justifying the second
factor bound by sqrt(D)W. Equations (3) and (5) consequently give

    Z>=S^2/[8sqrt(DB)W]
       >=S^2/[8sqrt(DB)(c+S)].                     (6)

Put Y=c+S>0, kappa=sqrt(1-delta), and L_0=sqrt(DB).
Using U>=f^2/T>=2f^2/Y in (4),

    R>=2(1-eta)f^2/Y+kappa sqrt(c)+S^2/(8L_0Y).

As c=Y-S>=0,

    sqrt(Y)-sqrt(c)=S/(sqrt(Y)+sqrt(c))<=S/sqrt(Y).

With t=S/sqrt(Y), the last two terms are therefore at least

    kappa sqrt(Y)-kappa t+t^2/(8L_0)
       >=kappa sqrt(Y)-2kappa^2 L_0,               (7)

by completing the square. This holds also for c=0. Finally minimize
2(1-eta)f^2/Y+kappa sqrt(Y) over positive Y. Its minimum is

    [3/2^(1/3)](1-eta)^(1/3)kappa^(2/3) f^(2/3).

This proves (1), including all positivity conditions. It is a finite
certificate for any such feasible matching, not just an optimum.
It need not pointwise dominate the earlier certificate with xi;
it trades that relative factor for an explicit additive square-root
volume cost under weaker auxiliary hypotheses.

## 3. Universal specialization and a precise limit of these estimates

For an original optimal fractional matching of mass F, restrict it to
L exactly as in the accepted proof. Under R<=C F^(2/3), the same
edge bounds give

    f>=F-4C^2 F^(4/3)/D,
    delta<=4C^2 F^(4/3)/B^2.

Taking D=F^(3/7), B=F^(5/7), and F^(2/21)>=8C^2
ensures f>=F/2 and delta<=1/2. The new finite certificate therefore
again proves R>=K_* F^(2/3)-O_C(F^(4/7)). Its additive cost
is at most 2sqrt(DB)=2F^(4/7); no positive-c scale, tau count,
xi estimate, or endpoint-concentration rate is required. Fixing C=3
gives the same universal dichotomy and absolute error form.

The absence of an exponent improvement is not accidental within
this particular threshold bookkeeping. Write D=F^d, B=F^b and
seek an error O(F^r) by separately bounding the terms just displayed.
The mass-loss, hub-relative and additive-volume costs respectively
require

    r>=1-d,       r>=2-2b,       r>=(d+b)/2.       (8)

The relative-credit error additionally has exponent
2/3+(d-b)/2. From the first two conditions,
d>=1-r and b>=1-r/2. The third then forces

    r>=1-3r/4, hence r>=4/7.

Equality is attained by d=3/7, b=5/7, where the relative-credit
exponent is 11/21<4/7. Thus these worst-case degree-count and
volume-cost estimates alone cannot certify a smaller exponent by
another threshold choice. This is a barrier to this set of separate
bounds, not a counterexample, a proof of optimal error, or evidence
that all their losses can be simultaneously realized by graphs.

To reach F^(1/3), a uniform estimate must exploit additional
incompatibility or retain more joint information. Merely invoking
qualitative endpoint concentration supplies no polynomial exceptional
mass bound. Furthermore it only applies after assuming asymptotic
sharpness; it cannot be treated as a uniform hypothesis for all graphs.
The present note does not bridge that gap.

## 4. The known family really requires the natural one-third scale

For the accepted matched K_(t^3,t) family, even t tending to infinity,

    F=(t^3+t)/2,
    R=t^3/[2(t+1)]+t^(5/2)/sqrt(t+1).

Elementary fixed-power expansions give

    R=(3/2)t^2-t+7/8+O(1/t),
    K_*F^(2/3)=(3/2)t^2+1+O(1/t^2).

Hence K_*F^(2/3)-R=t+1/8+O(1/t), asymptotic to
(2F)^(1/3). A universal remainder o(F^(1/3)) is therefore
impossible at this sharp leading coefficient. This does not prove
that O(F^(1/3)) suffices; an interval remains between this necessary
scale and the accepted O(F^(4/7)) upper error.

## Disposition and validation boundary

Concrete new result: retain Z in the unused ledger to obtain the
finite certificate (1), valid without a positive cross-edge hypothesis.
Concrete frontier: the analytic inequalities in (8) force the present
4/7 exponent if they are used separately. The natural one-third
scale is witnessed by an attributed family but not obtained uniformly.

The algebra, endpoint incidences, boundary c=0, denominator positivity,
Cauchy directions, scalar square completion and error exponents were
self-checked symbolically. Independent exact-artifact review is needed
before promoting this new certificate. No new universal remainder
improvement, novelty or extremal classification is claimed.
