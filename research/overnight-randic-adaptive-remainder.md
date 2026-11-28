# Adaptive matching-tail accounting improves the candidate Randić remainder

Written 2026-11-28. Bounded symbolic exploration. **Conditional on
independent acceptance of the retained-surplus ledger below and this
artifact, the following uniform improvement holds:**

    R >= [3/2^(1/3)]F^(2/3)-O(F^(64/117)).          (1)

Since 64/117<4/7, this is a smaller error exponent than the currently
accepted O(F^(4/7)). It is still larger than the necessary known-family
scale F^(1/3). No zero-error bound, optimal exponent, novelty, or
historical priority is claimed. This result is not promoted here.

The gain is a genuinely adaptive second restriction of the *same*
original optimal fractional matching. A quantitative matching-tail
inequality uses the unused-credit certificate's slack and its retained
Cauchy and AM-GM debts. It does not infer a polynomial rate from
qualitative endpoint concentration, and it does not repeat the old
single-stage threshold optimization.

Only this note was written. Numerical/search diagnostic usage is zero
seconds, queries zero, seed none. No numerical processes, core edits,
publication, commits, contacts or delegates were used.

## Inputs and acceptance boundary

The paid original-degree and relative-credit inputs are in the accepted
source `overnight-randic-sharp-stability.md`, SHA-256
`64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`.

The new retained-surplus source
`overnight-randic-remainder-frontier.md`, SHA-256
`e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`,
was still a candidate awaiting independent review when this continuation
began. Its needed stronger ledger is restated in Section 1, rather than
assuming only its closed scalar consequence. The theorem in (1) remains
conditional until both that ledger and the additional arguments here
have passed independent exact-artifact audit.

All degrees below remain original graph degrees. There is no transfer
of an induced graph's index or matching number.

## 1. Retain quantitative debts in the surplus certificate

Fix 1<=D<B. Put H={d>B}, N=V minus H, c=e(H,N),
delta=|H|/B<1, eta=sqrt(D/B)<1, A=1-eta and
kappa=sqrt(1-delta). Let feasible matching weights z of mass f>0
be supported on L={d<=D}; let ell_v be their loads. Define

    U=sum_e z_e/sqrt(d_ud_v),
    T=sum_e z_e sqrt(d_ud_v),
    S=sum_(v in L)ell_v d_N(v),
    W=sum_(v in L)ell_v d_v,
    Y=c+S,             L_0=sqrt(DB).

The candidate retained-surplus ledger proves

    R>=A U+kappa sqrt(c)+Z,
    Z>=S^2/(8L_0Y),
    2T<=W<=Y.                                     (2)

Here Z is a nonnegative unused internal-edge credit. Specifically it
is at least sum_(v in N) d_N(v)^2/[8sqrt(B)d_v^(3/2)]. The
second bound in (2) follows by Cauchy with ell_v<=1, d_v<=D
on loaded vertices and W<=c+S. The complete endpoint payment
and vertices with c_v=0 are handled explicitly in the cited source.
Positive f implies T,W,Y>0.

Put t=S/sqrt(Y). Since sqrt(Y)-sqrt(c)<=S/sqrt(Y), (2) gives

    R+2kappa^2 L_0
      >=A U+kappa sqrt(Y)+(t-4kappa L_0)^2/(8L_0).
                                                               (3)

This is stronger than dropping the completed square and immediately
minimizing the first two terms.

Now retain two additional nonnegative quantities:

    g=U-f^2/T>=0,           J=W-2T>=0.

Since 2T=W-J<=Y-J and T>0, we have 0<=J<Y and

    U>=g+2f^2/(Y-J)
      >=g+2f^2/Y+2f^2J/Y^2.

The scalar minimum of 2Af^2/Y+kappa sqrt(Y) is
K_* A^(1/3)kappa^(2/3)f^(2/3), where K_*=3/2^(1/3).
Consequently the finite, nonnegative slack

    E_slack=R+2kappa^2 L_0
                   -K_* A^(1/3)kappa^(2/3)f^(2/3)

satisfies the useful debt bounds

    E_slack>=A g+2Af^2J/Y^2.                      (4)

No near-equality hypothesis or asymptotic matching concentration is
used to prove (4).

## 2. A finite matching endpoint-tail inequality

Let mu=T/f. For a retained edge put a_e=sqrt(d_ud_v) and
b_e=(sqrt(d_u)-sqrt(d_v))^2. Direct sums give

    sum_e z_e b_e=J,
    sum_e z_e (a_e-mu)^2/a_e=T^2 g/f^2.           (5)

The second identity expands to
T+mu^2 U-2mu f=mu^2(U-f^2/T). It is not an unweighted
edge-count assertion.

Fix a degree threshold M>=8mu. If either endpoint has degree
greater than M, then either a_e>=M/4 or a_e<M/4. In the first
case a_e>=2mu and

    (a_e-mu)^2/a_e>=a_e/4>=M/16.

In the second case
b_e=d_u+d_v-2a_e>M/2. Thus pointwise

    1_{max(d_u,d_v)>M}
       <=(16/M)[b_e+(a_e-mu)^2/a_e].

Summing with z_e and then using (4), (5), and T<=Y/2 gives
the concrete tail certificate

    retained mass on edges with max(d_u,d_v)>M
       <=(16/M)[J+T^2g/f^2]
       <=12 E_slack Y^2/(A f^2 M).               (6)

This bound is in actual retained matching mass. Original optimal
matching mass removed *before* forming z must be counted separately.
That bookkeeping is essential in the two stages below.

## 3. First restriction: manufacture a quantitative tail budget

It suffices to consider graphs with

    R<=K_* F^(2/3),   F->infinity;                 (7)

graphs above that leading expression already satisfy the target lower
bound without error. Since K_*<3, the fixed C=3 edge estimates give

    m=O(F^(4/3))

with absolute constants. Start with any original optimal fractional
matching and retain only edges whose endpoint degrees are at most

    D_0=F^(53/117),     B_0=F^(83/117).

The first threshold chooses the matching restriction; the second
defines its paid-ledger hub partition. Let the resulting mass be f_0.
Counting original high-degree vertices gives

    F-f_0<=2m/D_0=O(F^(103/117)).                  (8)

In particular f_0~F. The finite parameters of Section 1 have scales

    eta_0=F^(-15/117),
    delta_0=O(F^(-10/117)),
    L_0=F^(68/117).

Thus all required factors are uniformly positive for sufficiently
large F. Using (7) in the definition of E_slack and bounding the
fixed powers on compact positive intervals,

    0<=E_slack,0
      =O(F^(2/3)[(F-f_0)/F+eta_0+delta_0]+L_0)
      =O(F^(68/117)).                             (9)

The mass, eta and delta portions separately have exponents
64/117, 63/117 and 68/117. The additive-volume part is also
68/117. No cancellation or unproved improvement of these terms
has been assumed.

For this first restriction, S_0<=W_0<=2m and c_0<=m, so
Y_0<=3m=O(F^(4/3)). Also T_0<=m and f_0~F imply
mu_0=O(F^(1/3)). Therefore the adaptive second degree threshold

    D_1=F^(43/117)

is at least 8mu_0 for all sufficiently large F: 43/117 exceeds
1/3=39/117. Applying (6), (9) gives

    retained first-stage mass with endpoint degree>D_1
       =O(F^((68+78-43)/117))
       =O(F^(103/117)).                           (10)

All constants and sufficiently-large-F thresholds here are absolute,
because C was fixed and every estimate uses only absolute inequalities.

## 4. Second restriction gives a smaller uniform error

Restrict the same original optimal matching further to endpoint
degrees at most D_1. Because D_1<D_0, it is exactly the matching
obtained by deleting from the first restriction the edges counted
in (10). Let its mass be f_1. Both sources of lost mass are counted:

    F-f_1=(F-f_0)+(f_0-f_1)=O(F^(103/117)).        (11)

Now use a new original-degree hub partition with

    B_1=F^(85/117).

This repartition changes neither the original graph nor its index.
The matching z_1 is supported inside its nonhub side because
D_1<B_1. Its finite certificate parameters satisfy

    eta_1=F^(-21/117),
    delta_1=O(F^(-14/117)),
    sqrt(D_1 B_1)=F^(64/117).

Applying the closed retained-surplus certificate to this matching,

    R>=K_*[(1-eta_1)(1-delta_1)]^(1/3)f_1^(2/3)
                                  -2(1-delta_1)sqrt(D_1B_1).

By (11), the relative matching-mass error is O(F^(-14/117)).
The mass error, delta error and additive-volume error therefore all
have final size O(F^(64/117)); the eta error has the smaller
exponent 57/117. This proves conditional theorem (1).

The proof is uniform over the class (7); its complement was already
handled. Enlarging the absolute implicit constant covers any bounded
F interval if an all-F error statement is desired, with F=0 immediate.
No finite zero-error result is inferred.

## 5. Why this passes the old barrier, and what it leaves open

The earlier separate-bound barrier assumed that the final low-degree
restriction lost up to 2m/D_1 mass. Here that naive count would
have exponent 113/117; the paid-certificate slack and matching
debts improve it to 103/117, while carefully retaining the first
restriction's removed mass. This new tail information is precisely
the additional ingredient absent from the single-stage optimization.

The qualitative statement that almost all matching endpoints have
the natural degree scale is not itself enough for (10). The explicit
finite debt identity and weighted tail inequality (6) supply the
needed quantitative rate under the below-leading-term hypothesis (7).
No polynomial convergence rate for every arbitrary sharp sequence
has been silently asserted.

The result still leaves a substantial gap to O(F^(1/3)), which the
known sharp family makes a necessary scale. The current proof does
not show optimality of 64/117, a uniform one-third remainder, a
classification, or literature novelty. Further adaptive stages or
stronger joint information would require a separately stated proof.
They are not assumed here.

## Validation and handoff

Self-review reconstructed the positive-debt inequality, both exact
weighted identities, the M>=8mu tail split, all mass losses from
the original optimum, the two distinct hub partitions, every exponent,
uniform positivity, and the distinction between a conditional new
theorem and an already accepted result. The candidate dependency and
this exact source require independent review before promotion.

Only this note was delivered; no numerical process, query, core edit
or publication was performed.
