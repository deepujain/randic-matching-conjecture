# A joint original hub payment with quadratic outside-row feedback

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite
lemmas pending independent exact-artifact audit.** Retaining the full
original hub volume in the cross spectral bound, and paying with
R_HH exactly once, gives a new slack with no h/B factor in its
leading term. The provisional weighted top-row lemma turns its hub
payment into quadratic rather than linear slack feedback.

This does not prove a new universal exponent. The resulting quadratic
inequality has an uncontrolled large branch unless an additional
hypothesis selects its small branch. Moreover, the current relative
matching-exception and surplus payments alone still have a one-half
separate-envelope barrier at natural cutoff. Lowering B cannot remove
that other boundary.

Only this assigned note was written. Queries zero; numerical/search
experiment time zero; seeds none. No numerics, scripts, delegates,
source/core edits, publication or commit. The 25-minute limit is a
bound, not a claimed duration. Historical novelty is unassessed.

## Sources and dependency boundary

Original paid inputs:

- `overnight-randic-hub-credit.md`, SHA-256
  `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`;
- `overnight-randic-remainder-frontier.md`, SHA-256
  `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.

The earlier full-payment obstruction was reread in
`overnight-randic-hub-loss-frontier.md`, SHA-256
`d5ecd9fae626f444a01fec33d4682d29a933f3a06026161a263405a23cd0ef39`.

The weighted top-row input is provisional:
`overnight-randic-weighted-row-frontier.md`, SHA-256
`f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`.
The all-hub consequences using that input remain conditional on its
independent acceptance. Section 1 is derived directly from original
degrees and does not require the top-row lemma.

## 1. Original hub credit retains a spectral-gap debt

For an arbitrary original partition H,N write

    a_u=d_N(u), p_u=d_H(u), d_u=a_u+p_u (u in H),
    c_v=d_H(v) (v in N), c=e(H,N)>0, e=e(H),
    X_tilde=sum_cross 1/sqrt(d_u c_v),
    R_HH=sum_(uv in E(H))1/sqrt(d_ud_v).

Let M be the cross zero-one matrix, sigma=||M||_2>0,
g_sp=c-sigma^2>=0, and

    lambda=sqrt(c/(c+2e)) in (0,1].

The vectors sqrt(d_u) on H and sqrt(c_v) on N have squared
norms c+2e and c. Thus

    sum_cross sqrt(d_u c_v)<=sigma sqrt(c(c+2e)),
    X_tilde>=lambda c/sigma.

The second inequality is reciprocal Cauchy over the c actual cross
edges. Hub rows with no cross edges cause no undefined edge term;
their internal degree is still included in c+2e.

Since (1-t)^(-1/2)>=1+t/2 for 0<=t<1,

    c/sigma>=sqrt(c)+g_sp/(2sqrt(c)).

Also 1-lambda<=e/c. Consequently

    X_tilde+R_HH
      >=sqrt(c)-P+lambda g_sp/(2sqrt(c)),
    P=(e/sqrt(c)-R_HH)_+.                         (1)

Indeed the untruncated estimate subtracts e/sqrt(c)-R_HH;
when that number is negative its extra positive credit can be
dropped. This is a finite joint payment of original cross and
original hub-internal contributions. It neither claims that R_HH
pays the entire loss nor replaces the graph by an edited one.

## 2. A new nonnegative paid slack

Now take H={d>B}, N=V minus H and a retained feasible matching
of mass f>0 supported on L={d<=D}, with 1<=D<B. Keep the
usual original used index U, matching denominator T, loads ell_v,
and define

    A_0=1-sqrt(D/B)>0, L_0=sqrt(DB),
    S=sum_v ell_v d_N(v), W=sum_v ell_v d_v, Y=c+S,
    K=c-sum_v ell_v d_H(v)>=0,
    J=W-2T>=0, g_match=U-f^2/T>=0.

The unused nonhub surplus is denoted Z, as in the fixed inputs.
Before any hub normalization those inputs give

    R>=A_0U+X_tilde+R_HH+Z,
    Z>=S^2/(8L_0Y), Y-(J+K)=2T>0.

Insert (1), complete the same surplus square, and retain J+K in
the matching Cauchy denominator. For

    E=R+2L_0+P-K_*A_0^(1/3)f^(2/3),
    K_*=3/2^(1/3),

one obtains the finite simultaneous debt bound

    E>=A_0g_match+2A_0f^2(J+K)/Y^2
                          +lambda g_sp/(2sqrt(c)). (2)

In particular

    E>=0,
    K<=E Y^2/(2A_0f^2),
    g_sp<=2sqrt(c)E/lambda.                       (3)

Here the scalar minimum is that of 2A_0f^2/Y+sqrt(Y).
There is no kappa=(1-h/B)^(1/2) factor in the leading term.
The retained matching exception is still paid by sqrt(D/B)U;
that payment has not been improved.

The R_HH term was used exactly once, in the definition of P.
It is not also retained as a separate nonnegative debt in (2).
Likewise Z is the same unused nonhub surplus in the original paid
ledger; it has not been counted again as independent hub payment.

## 3. Top rows turn the payment into a quadratic inequality

Use the provisional weighted top-row lemma with actual
C_u=sum_(v adjacent u)ell_v. Let k be the maximum cross degree
of a positively loaded column, so k<=max(0,floor(D)-1), and
choose I to be k rows of largest C_u. It states

    sum_(u outside I)a_u<=g_sp+K.

If every cross row degree is at least a>0, it follows that

    h<=k+(g_sp+K)/a
      <=k+Q_E E/a,
    Q_E=2sqrt(c)/lambda+Y^2/(2A_0f^2).             (4)

For h<=B/2, the original threshold gives a_u>B-h+1>B/2,
so one may take a=B/2. Since the hub graph is simple,
e<=h(h-1)/2<=h^2/2. Hence the exact paired payment has the
conditional upper bound

    P<=[k+2Q_E E/B]^2/(2sqrt(c)).                 (5)

Keeping the actual e and actual R_HH in (1) can improve (5);
the relaxed display deliberately drops that additional credit so
its feedback mechanism can be inspected explicitly.

For a transparent constant version suppose, in addition,

    R<=K_*F^(2/3), f>=F/2, A_0>=1/2,
    F^(4/3)/12<=c<=18F^(4/3), Y<=54F^(4/3),
    lambda>=1/sqrt(2), h<=B/2.                    (6)

These are explicit hypotheses, not a universal conclusion supplied
by this note. Then Q_E<=11676F^(2/3), and (5), using
(x+y)^2<=2x^2+2y^2 and sqrt(12)<4, gives

    P<=4k^2/F^(2/3)
                +C_quad E^2F^(2/3)/B^2,
    C_quad=3*10^9.                               (7)

The coefficient is sufficient because
4*(23352)^2<4*(24000)^2<3*10^9.

Let ell=F-f. The exact E definition and R<=K_*F^(2/3)
give an upper bound with no hub-relative leading-factor error:

    E<=3ell F^(-1/3)+3F^(2/3)sqrt(D/B)+2sqrt(DB)+P.

Combining with (7) and k<=D yields

    E<=A_base+b_quad E^2,
    A_base=3ell F^(-1/3)+3F^(2/3)sqrt(D/B)
                          +2sqrt(DB)+4D^2/F^(2/3),
    b_quad=C_quad F^(2/3)/B^2.                   (8)

This is quadratic feedback rather than the earlier linear feedback
with coefficient of order F^(4/3)/B^2.

## 4. The small-branch condition cannot be silently omitted

If an independent argument additionally establishes

    E<=B^2/(2C_quad F^(2/3)),                     (9)

then b_quad E<=1/2, and (8) implies E<=2A_base.
Without (9), this deduction is invalid: E<=A_base+b_quad E^2
also permits arbitrarily large E. For example every E>=1/b_quad
satisfies it whenever A_base>=0.

Thus the new payment does not automatically give a bound below
the old hub-threshold scale. Selecting the small branch needs a
proved bootstrap, continuity argument with all hypotheses maintained,
or another independently paid inequality. In particular (6) includes
h<=B/2 and a positive c lower bound; this task did not establish
those assumptions uniformly at a lower B.

For orientation only, if D has natural order F^(1/3) and E were
already of order sqrt(DB), the condition b_quad E bounded would
compare the exponents 5/6-3b/2 when B=F^b. This illustrates why
quadratic feedback can behave differently, but is not a theorem
producing such an E estimate or a valid universal cutoff schedule.

## 5. A separate exact obstruction to improving the exponent by B alone

Even a successful hub payment does not remove the current matching
exception. Its separate leading-factor allowance and the surplus
allowance have scales

    P_match=F^(2/3)sqrt(D/B),
    P_surplus=sqrt(DB).

Their product is the exact identity

    P_match P_surplus=F^(2/3)D.                   (10)

Consequently max(P_match,P_surplus)>=F^(1/3)sqrt(D).
At any cutoff D at least a fixed positive multiple of F^(1/3),
these two separate positive allowances alone have a one-half
power floor, for every B, including non-power choices. They balance
at B=F^(2/3) in this unweighted comparison.

This is a barrier to keeping these two bounds as independent
payments; it is not a graph lower bound or a claim that a graph
realizes both losses. In particular it identifies another necessary
change before a lower B can improve the current universal exponent:
the original relative matching-exception payment must be sharpened
or jointly paid as well. Merely solving the quadratic hub feedback
would leave (10) intact.

## 6. The retained nonzero payment is necessary on the sharp family

The earlier obstruction has even t, a matched core of order t^3,
t clique hubs, and all cross edges. It has

    c=t^4, e=t(t-1)/2, g_sp=0,
    R_HH=t(t-1)/[2(t^3+t-1)].

On this family,

    P=(t-1)/(2t)-t(t-1)/[2(t^3+t-1)] ->1/2,
    sqrt(c)-X_tilde-R_HH ->1/2.

Thus (1)'s paired allowance is asymptotically exact there. The
coefficient of e/sqrt(c) cannot be decreased to a fixed number
less than one in a uniform assertion of this form, even retaining
the full original R_HH. Zero-cost hub payment remains false.
This does not rule out an order-one payment on a larger class or
a different weighted original-volume inequality.

## Validation and stopping boundary

Self-review checked the original-degree spectral norm bound,
the reciprocal inequalities and gap coefficient, clipping of the
paired credit, all matching and cross-load debts, the single use
of R_HH and Z, conditional top-row dependence, coefficients in
(6)-(8), the large quadratic branch, exact product (10), and the
sharp-family asymptotic payment. No new universal exponent follows.

The direct original-hub spectral lemma (1)-(3) is independent of
the provisional top-row result. Conclusions (4)-(9) are conditional
on that result and their stated finite hypotheses. All new claims
require independent exact-source audit before promotion. The task
stops at the finite joint inequality, the explicit missing branch
condition, and the remaining matching-exception boundary.
